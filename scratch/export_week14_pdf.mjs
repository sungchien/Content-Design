import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { execFileSync, spawn } from "node:child_process";

const CHROME_PATH = [
  "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
  "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe",
  "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe",
].find((p) => fs.existsSync(p));

const MPE_STYLES = [
  path.join(
    os.homedir(),
    ".vscode",
    "extensions",
    "shd101wyy.markdown-preview-enhanced-0.8.42",
    "crossnote",
    "styles"
  ),
  "C:\\Users\\Leo\\.vscode\\extensions\\shd101wyy.markdown-preview-enhanced-0.8.42\\crossnote\\styles",
].find((p) => fs.existsSync(p));

function parseFrontmatter(mdText) {
  const m = mdText.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n([\s\S]*)$/);
  if (!m) return { meta: {}, body: mdText };
  const yaml = m[1];
  const body = m[2];
  const headerMatch = yaml.match(/headerTemplate:\s*'([\s\S]*?)'/);
  const footerMatch = yaml.match(/footerTemplate:\s*'([\s\S]*?)'/);
  return {
    meta: {
      headerTemplate: headerMatch ? headerMatch[1] : "",
      footerTemplate: footerMatch ? footerMatch[1] : "",
    },
    body,
  };
}

function cmToInches(cmStr) {
  const n = parseFloat(cmStr);
  return n / 2.54;
}

function renderMdWithPython(tmpMdPath) {
  const pyCode = `
import re, sys
from pathlib import Path
from markdown_it import MarkdownIt

md = MarkdownIt("gfm-like", {"html": True, "breaks": False, "linkify": False})
text = Path(sys.argv[1]).read_text(encoding="utf-8")
html = md.render(text)
# Convert GFM task list markers inside <li> into crisp checkboxes
html = re.sub(r"<li>\\s*\\[x\\]\\s*", '<li class="task-list-item"><input type="checkbox" checked disabled> ', html, flags=re.I)
html = re.sub(r"<li>\\s*\\[ \\]\\s*", '<li class="task-list-item"><input type="checkbox" disabled> ', html)
sys.stdout.buffer.write(html.encode("utf-8"))
`;
  return execFileSync("python", ["-c", pyCode, tmpMdPath], {
    encoding: "utf8",
    maxBuffer: 20 * 1024 * 1024,
  });
}

function mdToHtml(mdPath) {
  const absMd = path.resolve(mdPath);
  const raw = fs.readFileSync(absMd, "utf8");
  const { meta, body } = parseFrontmatter(raw);

  let inlineStyle = "";
  let mdBody = body;
  const styleMatch = body.match(/^\s*(<style>[\s\S]*?<\/style>)\s*/);
  if (styleMatch) {
    inlineStyle = styleMatch[1];
    mdBody = body.slice(styleMatch[0].length);
  }

  const tmpMd = path.resolve("scratch", `${path.basename(absMd, ".md")}_body.md`);
  fs.writeFileSync(tmpMd, mdBody, "utf8");

  const bodyHtml = renderMdWithPython(tmpMd);

  const githubCss = MPE_STYLES
    ? fs.readFileSync(
        path.join(MPE_STYLES, "preview_theme", "github-light.css"),
        "utf8"
      )
    : "";

  const fullHtml = `<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<base href="file:///${path.dirname(absMd).replace(/\\/g, "/")}/">
<style>
${githubCss}
html, body {
  background: #ffffff !important;
  color: #24292e;
  margin: 0;
  padding: 0;
}
.markdown-preview {
  padding: 0 !important;
  margin: 0 !important;
  max-width: 100% !important;
  box-sizing: border-box;
}
img {
  max-width: 100% !important;
  height: auto !important;
  display: block;
  margin: 1em auto;
  page-break-inside: avoid;
}
blockquote {
  border-left: 4px solid #dfe2e5;
  padding: 0.4em 1em;
  color: #24292e;
  margin: 1em 0;
  background: #fafbfc;
  page-break-inside: avoid;
}
h3, h4 {
  page-break-after: avoid;
}
li.task-list-item {
  list-style-type: none;
  margin-left: -1.2em;
}
li.task-list-item input[type="checkbox"] {
  margin-right: 0.45em;
  transform: scale(1.1);
  vertical-align: middle;
}
</style>
${inlineStyle}
</head>
<body class="markdown-preview">
${bodyHtml}
</body>
</html>`;

  const htmlPath = path.resolve("scratch", `${path.basename(absMd, ".md")}.html`);
  fs.writeFileSync(htmlPath, fullHtml, "utf8");
  return { htmlPath, meta };
}

async function printHtmlToPdf(htmlPath, pdfPath, meta) {
  const userDataDir = path.resolve("scratch", "chrome_profile_" + process.pid);
  fs.mkdirSync(userDataDir, { recursive: true });

  const port = 9223 + Math.floor(Math.random() * 500);
  const chrome = spawn(
    CHROME_PATH,
    [
      "--headless=new",
      "--disable-gpu",
      `--remote-debugging-port=${port}`,
      `--user-data-dir=${userDataDir}`,
      "--allow-file-access-from-files",
      "about:blank",
    ],
    { stdio: "ignore" }
  );

  try {
    let targets = null;
    for (let i = 0; i < 40; i++) {
      try {
        const res = await fetch(`http://127.0.0.1:${port}/json/list`);
        targets = await res.json();
        if (targets && targets.length > 0) break;
      } catch {}
      await new Promise((r) => setTimeout(r, 150));
    }
    if (!targets || targets.length === 0) {
      throw new Error("Chrome DevTools endpoint failed to start");
    }

    const pageTarget = targets.find((t) => t.type === "page") || targets[0];
    const ws = new WebSocket(pageTarget.webSocketDebuggerUrl);
    await new Promise((resolve, reject) => {
      ws.addEventListener("open", resolve, { once: true });
      ws.addEventListener("error", reject, { once: true });
    });

    let msgId = 1;
    const pending = new Map();
    const waiters = new Map();
    ws.addEventListener("message", (ev) => {
      const data = JSON.parse(ev.data);
      if (data.id && pending.has(data.id)) {
        const { resolve, reject } = pending.get(data.id);
        pending.delete(data.id);
        if (data.error) reject(new Error(JSON.stringify(data.error)));
        else resolve(data.result);
      } else if (data.method && waiters.has(data.method)) {
        const list = waiters.get(data.method);
        waiters.delete(data.method);
        for (const fn of list) fn(data.params);
      }
    });

    const call = (method, params = {}) =>
      new Promise((resolve, reject) => {
        const id = msgId++;
        pending.set(id, { resolve, reject });
        ws.send(JSON.stringify({ id, method, params }));
      });

    const waitForEvent = (method) =>
      new Promise((resolve) => {
        if (!waiters.has(method)) waiters.set(method, []);
        waiters.get(method).push(resolve);
      });

    await call("Page.enable");
    const loadPromise = waitForEvent("Page.loadEventFired");
    const fileUrl = "file:///" + htmlPath.replace(/\\/g, "/");
    await call("Page.navigate", { url: fileUrl });
    await loadPromise;

    await call("Runtime.evaluate", {
      expression: `Promise.all([
        document.fonts.ready,
        ...Array.from(document.images).map(img => img.complete ? Promise.resolve() : new Promise(r => { img.onload = r; img.onerror = r; }))
      ])`,
      awaitPromise: true,
    });

    const m = cmToInches("1.5cm");
    const { data: pdfBase64 } = await call("Page.printToPDF", {
      printBackground: true,
      paperWidth: 8.5,
      paperHeight: 11,
      marginTop: m,
      marginBottom: m,
      marginLeft: m,
      marginRight: m,
      displayHeaderFooter: true,
      headerTemplate: meta.headerTemplate || "<span></span>",
      footerTemplate: meta.footerTemplate || "<span></span>",
    });

    fs.writeFileSync(pdfPath, Buffer.from(pdfBase64, "base64"));
    ws.close();
  } finally {
    chrome.kill();
    try {
      fs.rmSync(userDataDir, { recursive: true, force: true });
    } catch {}
  }
}

async function main() {
  const files = process.argv.slice(2);
  for (const mdFile of files) {
    const { htmlPath, meta } = mdToHtml(mdFile);
    const pdfPath = path.resolve(
      path.dirname(mdFile),
      path.basename(mdFile, ".md") + ".pdf"
    );
    await printHtmlToPdf(htmlPath, pdfPath, meta);
    console.log("Exported PDF:", pdfPath);
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
