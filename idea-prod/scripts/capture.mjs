#!/usr/bin/env node
// Takes the pictures for a design review of a web app, and puts them together on contact sheets.
//
// Run it from the project, which must have Playwright installed:
//   node <skill>/scripts/capture.mjs --url http://localhost:3000 --paths /,/accounts --out /tmp/review
//
//   --setup file.mjs   its default export gets a page and prepares it, for example by signing in
//   --widths 320,390,820,1440    widths in pixels
//   --themes light,dark
//   --text-200         also takes 390 px with text at 200%
//   --ignore-https-errors        for a private certificate in a rehearsal
//
// CHROMIUM_PATH names a browser when Playwright's own is not installed.
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { createRequire } from "node:module";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";
import { parseArgs } from "node:util";

const { values: options } = parseArgs({
  options: {
    url: { type: "string" },
    paths: { type: "string", default: "/" },
    out: { type: "string" },
    setup: { type: "string" },
    widths: { type: "string", default: "320,390,820,1440" },
    themes: { type: "string", default: "light,dark" },
    "text-200": { type: "boolean", default: false },
    "ignore-https-errors": { type: "boolean", default: false },
  },
});
if (!options.url || !options.out) {
  console.error("Give --url and --out. The top of this file explains the options.");
  process.exit(2);
}

const load = createRequire(join(process.cwd(), "package.json"));
let chromium;
for (const name of ["playwright", "@playwright/test"]) {
  try {
    ({ chromium } = load(name));
    break;
  } catch {}
}
if (!chromium) {
  console.error("Playwright was not found. Run this from a project that has it installed.");
  process.exit(2);
}

const list = (text) => text.split(",").map((item) => item.trim()).filter(Boolean);
const paths = list(options.paths);
const views = list(options.widths).map((width) => ({ name: `${width}`, width: Number(width) }));
if (options["text-200"]) views.push({ name: "390-text200", width: 390, text: "200%" });
const themes = list(options.themes);
mkdirSync(options.out, { recursive: true });

const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH || undefined });
const ignoreHTTPSErrors = options["ignore-https-errors"];
let storageState;
if (options.setup) {
  const context = await browser.newContext({ ignoreHTTPSErrors, baseURL: options.url });
  const { default: setup } = await import(pathToFileURL(resolve(options.setup)));
  await setup(await context.newPage());
  storageState = await context.storageState();
  await context.close();
}

const problems = [];
const shots = [];
for (const theme of themes) {
  for (const view of views) {
    const context = await browser.newContext({
      ignoreHTTPSErrors,
      storageState,
      baseURL: options.url,
      colorScheme: theme,
      reducedMotion: "reduce",
      viewport: { width: view.width, height: view.width < 600 ? 844 : 900 },
    });
    const page = await context.newPage();
    if (view.text) {
      // Before the page draws, as a browser setting would be. Charts often measure text only once.
      await page.addInitScript((size) => {
        const enlarge = () => {
          if (!document.documentElement) return false;
          document.documentElement.style.fontSize = size;
          return true;
        };
        if (!enlarge())
          new MutationObserver((_, observer) => enlarge() && observer.disconnect()).observe(document, {
            childList: true,
          });
      }, view.text);
    }
    for (const path of paths) {
      const label = `${path} ${view.name} ${theme}`;
      const onError = (error) => problems.push(`${label}: ${error.message}`);
      page.on("pageerror", onError);
      await page.goto(path, { waitUntil: "networkidle" });
      await page.evaluate(() => document.fonts.ready);
      const wide = await page.evaluate(
        () => document.documentElement.scrollWidth - document.documentElement.clientWidth,
      );
      if (wide > 0) problems.push(`${label}: scrolls sideways by ${wide} px`);
      // The first screen as people see it. Only here are fixed bars where they belong.
      const name = `${path.replace(/\W+/g, "-").replace(/^-|-$/g, "") || "home"}-${view.name}-${theme}`;
      await page.screenshot({ path: join(options.out, `${name}.png`) });
      // The whole page, without fixed bars, which the picture above shows in their place.
      await page.evaluate(() => {
        for (const element of document.querySelectorAll("body *"))
          if (getComputedStyle(element).position === "fixed") element.style.visibility = "hidden";
      });
      await page.screenshot({ path: join(options.out, `${name}-full.png`), fullPage: true });
      shots.push({ name, view, theme });
      page.off("pageerror", onError);
    }
    await context.close();
  }
}

// One sheet for each width and theme: every page side by side, so that differences stand out.
const sheetPage = await browser.newPage();
for (const theme of themes) {
  for (const view of views) {
    const figures = shots
      .filter((shot) => shot.view === view && shot.theme === theme)
      .map(({ name }) => {
        const data = readFileSync(join(options.out, `${name}-full.png`)).toString("base64");
        return `<figure><figcaption>${name}</figcaption><img src="data:image/png;base64,${data}"></figure>`;
      });
    const shown = view.width < 600 ? view.width : Math.round(view.width / 2);
    const html = `<style>body{margin:16px;display:flex;gap:16px;background:#888;font:14px sans-serif;width:max-content}
      figure{margin:0}img{width:${shown}px;display:block}</style>${figures.join("")}`;
    await sheetPage.setContent(html, { waitUntil: "load" });
    const width = (shown + 16) * figures.length + 32;
    await sheetPage.setViewportSize({ width, height: 400 });
    await sheetPage.screenshot({
      path: join(options.out, `sheet-${view.name}-${theme}.png`),
      fullPage: true,
    });
  }
}
await browser.close();
writeFileSync(join(options.out, "problems.txt"), problems.map((line) => `${line}\n`).join(""));
console.log(`${shots.length * 2} pictures and ${views.length * themes.length} sheets in ${options.out}`);
console.log(problems.length ? `Problems:\n${problems.join("\n")}` : "No page errors and no sideways scrolling.");
