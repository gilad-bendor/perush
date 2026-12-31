import { afterEach, beforeEach, describe, expect, test } from "./test-kit.ts";
import { mkdtemp, mkdir, readFile, rm, stat, utimes, writeFile } from "fs/promises";
import { spawnSync } from "child_process";
import { existsSync } from "fs";
import { tmpdir } from "os";
import { dirname, join } from "path";
import { setTimeout as sleep } from "timers/promises";
import { HtmlMirror, NO_JEKYLL_PATH, SITE_INDEX_PATH, htmlPathFor, isMirroredFile, mirroredHref, pageBreadcrumbs } from "../src/html/html-mirror.ts";
import { folderIndexPages, mirrorSummary, siteIndexPage } from "../src/html/folder-index.ts";
import { md5Of } from "../src/html/layout-module.ts";

describe("isMirroredFile", () => {
    test("every Markdown file gets a page", () => {
        expect(isMirroredFile("פירוש/a.rtl.md")).toBe(true);
        expect(isMirroredFile("docs/notes.md")).toBe(true);
        expect(isMirroredFile("_scratch_1.rtl.md")).toBe(true);
    });

    test("AI output included - its bytes are verbatim, its reading is not", () => {
        expect(isMirroredFile("a.ai.md")).toBe(true);
        expect(isMirroredFile("a.ai.rtl.md")).toBe(true);
    });

    test("except the terminal recordings, which are not Markdown at all", () => {
        expect(isMirroredFile("claude-sessions/a.script.md")).toBe(false);
        expect(isMirroredFile("claude-sessions/a.script.rtl.md")).toBe(false);
    });

    test("and anything that is not Markdown", () => {
        expect(isMirroredFile("a.txt")).toBe(false);
    });
});

describe("htmlPathFor", () => {
    test("mirrors the path under _HTML-FROM-MD, .md becoming .html", () => {
        expect(htmlPathFor("פירוש/1-בראשית/a.rtl.md")).toBe("docs/_HTML-FROM-MD/פירוש/1-בראשית/a.rtl.html");
        expect(htmlPathFor("notes.md")).toBe("docs/_HTML-FROM-MD/notes.html");
    });

    test("a path climbing out of the tree leaves the mirror's prefix behind", () => {
        // What the /api/print/ handler checks for, to keep the endpoint from serving any .html on disk.
        expect(htmlPathFor("../../../etc/passwd.md").startsWith("docs/_HTML-FROM-MD/")).toBe(false);
        expect(htmlPathFor("a/../../b.md").startsWith("docs/_HTML-FROM-MD/")).toBe(false);
        expect(htmlPathFor("a/../b.md")).toBe("docs/_HTML-FROM-MD/b.html");
    });

    test("an index.md does not take its folder's index.html", () => {
        expect(htmlPathFor("a/index.md")).toBe("docs/_HTML-FROM-MD/a/index.md.html");
        // On a disk that ignores case, INDEX.html is index.html.
        expect(htmlPathFor("a/INDEX.md")).toBe("docs/_HTML-FROM-MD/a/INDEX.md.html");
        expect(htmlPathFor("a/Index.md")).toBe("docs/_HTML-FROM-MD/a/Index.md.html");
        expect(htmlPathFor("a/index.rtl.md")).toBe("docs/_HTML-FROM-MD/a/index.rtl.html");
    });
});

describe("mirroredHref", () => {
    const from = "פירוש/1-בראשית/a.rtl.md";

    test("a link to a mirrored file leads to its page, the path as relative as before", () => {
        expect(mirroredHref(from, "../../נספחים/b.rtl.md")).toBe("../../נספחים/b.rtl.html");
        expect(mirroredHref(from, "c.md")).toBe("c.html");
    });

    test("keeps an anchor", () => {
        expect(mirroredHref(from, "c.rtl.md#section")).toBe("c.rtl.html#section");
    });

    test("a leading / is the root of the served tree", () => {
        expect(mirroredHref(from, "/נספחים/b.rtl.md")).toBe("../../נספחים/b.rtl.html");
    });

    test("a file with no page is reached back in the tree - two folders further away", () => {
        expect(mirroredHref(from, "b.script.md")).toBe("../../../../פירוש/1-בראשית/b.script.md");
        expect(mirroredHref(from, "image.png")).toBe("../../../../פירוש/1-בראשית/image.png");
        expect(mirroredHref("notes.md", "dir/")).toBe("../../dir/");
    });

    test("leaves external links and bare anchors alone", () => {
        expect(mirroredHref(from, "https://example.com/a.md")).toBe("https://example.com/a.md");
        expect(mirroredHref(from, "mailto:a@b.c")).toBe("mailto:a@b.c");
        expect(mirroredHref(from, "#section")).toBe("#section");
    });
});

describe("pageBreadcrumbs", () => {
    test("up the tree the way the page's folder index goes, and the page's own name last", () => {
        expect(pageBreadcrumbs("פירוש/1-בראשית/a.rtl.md")).toEqual([
            { name: "פירוש", href: "../../../index.html" },
            { name: "_HTML-FROM-MD", href: "../../index.html" },
            { name: "פירוש", href: "../index.html" },
            { name: "1-בראשית", href: "index.html" },
            { name: "a" },
        ]);
    });

    test("a page at the mirror's root starts from the site all the same", () => {
        expect(pageBreadcrumbs("notes.md")).toEqual([
            { name: "פירוש", href: "../index.html" },
            { name: "_HTML-FROM-MD", href: "index.html" },
            { name: "notes" },
        ]);
    });
});

describe("HtmlMirror", () => {
    let root: string;
    const RENDERER_MTIME = 1_000_000;       // long before any file the tests write
    const mirror = () => new HtmlMirror(root, RENDERER_MTIME);
    const page = (mdPath: string) => join(root, htmlPathFor(mdPath));
    const git = (...args: string[]) => spawnSync("git", args, { cwd: root });
    const write = async (mdPath: string, content: string) => {
        await mkdir(dirname(join(root, mdPath)), { recursive: true });
        await writeFile(join(root, mdPath), content);
    };

    beforeEach(async () => {
        root = await mkdtemp(join(tmpdir(), "html-mirror-"));
    });
    afterEach(async () => {
        await rm(root, { recursive: true, force: true });
    });

    test("renders a missing page, and leaves a fresh one alone", async () => {
        await write("a/b.rtl.md", "# כותרת");
        const m = mirror();
        expect(await m.syncFile("a/b.rtl.md")).toBe("rendered");
        expect(await readFile(page("a/b.rtl.md"), "utf-8")).toContain('<h1 id="כותרת" data-running-title="כותרת">כותרת</h1>');
        expect(await readFile(page("a/b.rtl.md"), "utf-8")).toContain('<nav class="breadcrumbs"><a dir="auto" href="../../index.html">פירוש</a> / ');
        expect(await m.syncFile("a/b.rtl.md")).toBe("fresh");
    });

    test("a mirror that knows no dependencies yet renders the page, and writes nothing", async () => {
        await write("b.md", "one");
        await mirror().syncFile("b.md");
        // A fresh mirror cannot tell what the page was built from, so it has to build it again -
        // which is the startup sweep, and why it costs almost no writes.
        expect(await mirror().syncFile("b.md")).toBe("unchanged");
    });

    test("re-renders a page older than its file", async () => {
        await write("b.md", "one");
        await mirror().syncFile("b.md");
        await write("b.md", "two");
        const old = new Date(Date.now() - 60_000);
        await utimes(page("b.md"), old, old);
        expect(await mirror().syncFile("b.md")).toBe("rendered");
        expect(await readFile(page("b.md"), "utf-8")).toContain("two");
    });

    test("a renderer newer than the page keeps it from ever being called fresh", async () => {
        await write("b.md", "one");
        const m = mirror();
        await m.syncFile("b.md");
        expect(await m.syncFile("b.md")).toBe("fresh");

        // The same page and the same dependencies, but a renderer that has moved on since.
        const newer = new HtmlMirror(root, Date.now() + 60_000);
        await newer.syncFile("b.md");
        expect(await newer.syncFile("b.md")).toBe("unchanged");
    });

    test("a page identical to the one on disk is touched, so the next sweep skips it", async () => {
        await write("b.md", "one");
        const m = mirror();
        await m.syncFile("b.md");
        const old = new Date(Date.now() - 60_000);
        await utimes(page("b.md"), old, old);
        expect(await mirror().syncFile("b.md")).toBe("unchanged");
        expect((await stat(page("b.md"))).mtimeMs).toBeGreaterThan(old.getTime());
    });

    test("deletes the page of a file that is gone, and the folders left empty", async () => {
        await write("x/y/b.md", "text");
        await write("x/c.md", "text");
        await mirror().syncFile("x/y/b.md");
        await mirror().syncFile("x/c.md");
        await rm(join(root, "x/y/b.md"));
        expect(await mirror().syncFile("x/y/b.md")).toBe("removed");
        expect(existsSync(join(root, "docs/_HTML-FROM-MD/x/y"))).toBe(false);
        expect(existsSync(page("x/c.md"))).toBe(true);
        expect(await mirror().syncFile("x/y/b.md")).toBe("absent");
    });

    test("renders AI output like anything else", async () => {
        await write("a.ai.rtl.md", "| x | y |\n|---|---|\n| 1 | 2 |");
        expect(await mirror().syncFile("a.ai.rtl.md")).toBe("rendered");
        expect(await readFile(page("a.ai.rtl.md"), "utf-8")).toContain("<th>x</th>");
    });

    test("never renders a terminal recording", async () => {
        await write("a.script.rtl.md", "text");
        expect(await mirror().syncFile("a.script.rtl.md")).toBe("absent");
        expect(existsSync(page("a.script.rtl.md"))).toBe(false);
    });

    test("syncTree renders the tree and deletes the pages it no longer holds", async () => {
        await write("a.md", "a");
        await write("dir/b.rtl.md", "b");
        expect(await mirror().syncTree(["a.md", "dir/", "dir/b.rtl.md"])).toEqual({ rendered: 2, removed: 0, indexes: 5 });   // both mirrors' indexes, and docs/index.html

        expect(await mirror().syncTree(["a.md"])).toEqual({ rendered: 0, removed: 1, indexes: 4 });   // docs/index.html, showing no counts, is left as it was
        expect(existsSync(page("dir/b.rtl.md"))).toBe(false);
        expect(existsSync(join(root, "docs/_HTML-FROM-MD/dir"))).toBe(false);
    });

    test("syncTree takes an empty tree for a failed walk, and deletes nothing", async () => {
        await write("a.md", "a");
        await mirror().syncTree(["a.md"]);
        expect(await mirror().syncTree([])).toEqual({ rendered: 0, removed: 0, indexes: 0 });
        expect(existsSync(page("a.md"))).toBe(true);
    });

    test("every folder gets an index, rewritten only when the pages change", async () => {
        await write("a.md", "a");
        await write("x/y/b.rtl.md", "b");
        const m = mirror();
        expect((await m.syncTree(["a.md", "x/", "x/y/", "x/y/b.rtl.md"])).indexes).toBe(7);     // both mirrors' indexes, and docs/index.html
        for (const folder of ["", "x/", "x/y/"]) {
            expect(existsSync(join(root, `docs/_HTML-FROM-MD/${folder}index.html`))).toBe(true);
        }
        expect((await m.syncTree(["a.md", "x/", "x/y/", "x/y/b.rtl.md"])).indexes).toBe(0);
    });

    test("an index is not mistaken for a page whose file is gone", async () => {
        await write("x/b.md", "b");
        const m = mirror();
        await m.syncTree(["x/", "x/b.md"]);
        expect((await m.syncTree(["x/", "x/b.md"])).removed).toBe(0);
    });

    test("a page embedding another file is rebuilt when that file changes", async () => {
        await write("a.rtl.md", '# מארח\n<כלול-בהדפסה מקור="dir/b.rtl.md">');
        await write("dir/b.rtl.md", "טקסט ראשון");
        const m = mirror();
        expect(await m.syncFile("a.rtl.md")).toBe("rendered");
        expect(await readFile(page("a.rtl.md"), "utf-8")).toContain("טקסט ראשון");

        await write("dir/b.rtl.md", "טקסט שני");
        expect(await m.syncFile("a.rtl.md")).toBe("rendered");
        expect(await readFile(page("a.rtl.md"), "utf-8")).toContain("טקסט שני");
    });

    test("an embedded file that changes brings every page that holds it along", async () => {
        await write("a.rtl.md", '<כלול-בהדפסה מקור="b.rtl.md">');
        await write("c.rtl.md", '<כלול-בהדפסה מקור="b.rtl.md">');
        await write("b.rtl.md", "ראשון");
        const m = mirror();
        await m.syncTree(["a.rtl.md", "b.rtl.md", "c.rtl.md"]);

        await write("b.rtl.md", "שני");
        m.scheduleSync("b.rtl.md");
        await sleep(600);
        for (const holder of ["a.rtl.md", "c.rtl.md"]) {
            expect(await readFile(page(holder), "utf-8")).toContain("שני");
        }
    });

    test("a file that was missing when the page was built is a dependency all the same", async () => {
        await write("a.rtl.md", '<כלול-בהדפסה מקור="b.rtl.md">');
        const m = mirror();
        await m.syncFile("a.rtl.md");
        expect(await readFile(page("a.rtl.md"), "utf-8")).toContain("לא נמצא");

        await write("b.rtl.md", "הנה הוא");
        m.scheduleSync("b.rtl.md");
        await sleep(600);
        expect(await readFile(page("a.rtl.md"), "utf-8")).toContain("הנה הוא");
    });

    test("a file is laid out by its layout module, which is a dependency of its page and of a book holding it", async () => {
        const lines = "**1** א,\n**2** ב,\n**3** ג,\n**4** ד.";
        await write("t/translation.rtl.md", lines);
        await write("book.rtl.md", '<כלול-בהדפסה מקור="t/translation.rtl.md">');
        const m = mirror();
        await m.syncTree(["t/", "t/translation.rtl.md", "book.rtl.md"]);
        const rows = async (mdPath: string) =>
            ((await readFile(page(mdPath), "utf-8")).match(/class="line-row"/g) ?? []).length;
        expect(await rows("t/translation.rtl.md")).toBe(0);            // the editor groups nothing by itself

        // The layout file appears, importing logic of its own - and the watcher's event for it reaches both pages.
        await write("t/logic.ts", "export const groups = [{ from: 0, to: 3, rowStarts: [2], margins: [5, 5, 5, 5] }];");
        await write("t/translation.rtl.layout.ts", `import { groups } from "./logic.ts";\nexport default () => ({ sourceMd5: "${md5Of(lines)}", groups });`);
        m.scheduleSync("t/translation.rtl.layout.ts");
        await sleep(600);
        expect(await rows("t/translation.rtl.md")).toBe(2);
        expect(await rows("book.rtl.md")).toBe(2);
        expect(await readFile(page("t/translation.rtl.md"), "utf-8")).not.toMatch(/[\uE001-\uE006]/);

        // An edit to what it imports reaches them too.
        await write("t/logic.ts", "export const groups = [{ from: 0, to: 3, rowStarts: [1, 2, 3], margins: [5, 5, 5, 5] }];");
        m.scheduleSync("t/logic.ts");
        await sleep(600);
        expect(await rows("book.rtl.md")).toBe(4);
    });

    test("a book made of one file prints with that file's page and pdf - and follows its layout module", async () => {
        const text = "# ספר\n\n## פרק א\n\nא\n\n### סעיף\n\nב\n\n## פרק ב\n\nג";
        await write("t/translation.rtl.md", text);
        await write("t/title.ts", 'export const title = ({ chain }: { chain: { level: number, text: string }[] }) => chain.map(h => h.level + h.text).join(" / ");');
        await write("t/translation.rtl.layout.ts", `import { title } from "./title.ts";
export default () => ({ sourceMd5: "${md5Of(text)}", page: { fontSize: 10 }, pdf: { indexDepth: 2, footerTitle: title } });`);
        await write("book.rtl.md", '<כלול-בהדפסה מקור="t/translation.rtl.md" כותרות="+1">');
        const m = mirror();
        await m.syncTree(["t/", "t/translation.rtl.md", "book.rtl.md"]);
        let html = await readFile(page("book.rtl.md"), "utf-8");
        expect(html).toContain("font-size: 10pt");
        expect(html).toContain(".index li.index-level-4");              // the ### of the file is a #### in the book
        expect(html).not.toContain(".index li.index-level-3");
        expect(html).toContain('data-running-title="1ספר / 2פרק א / 3סעיף"');

        // An edit to what the file's module imports reaches the book.
        await write("t/title.ts", 'export const title = () => "כותרת";');
        m.scheduleSync("t/title.ts");
        await sleep(600);
        html = await readFile(page("book.rtl.md"), "utf-8");
        expect(html).toContain('data-running-title="כותרת"');
        expect(html).not.toContain("1ספר");
    });

    test("a layout that goes wrong is ignored, and said so at the top of the page", async () => {
        await write("t/translation.rtl.md", "**1** א,\n**2** ב,");
        await write("t/.layout.ts", 'import { x } from "fontkit";\nexport default () => null;');
        expect(await mirror().syncFile("t/translation.rtl.md")).toBe("rendered");
        const html = await readFile(page("t/translation.rtl.md"), "utf-8");
        expect(html).toContain("א,<br>");
        expect(html).toContain("העימוד לא הוחל");
        expect(html).toContain("only files of the repository");
    });

    test("a page loads the font from docs/_fonts/, which the sweep fills, and takes its print settings from its layout", async () => {
        await write("t/u/translation.rtl.md", "# א\n\nטקסט\n\n# ב");
        await write("t/.layout.ts", "export default () => ({ page: { fontSize: 10 }, pageBreakBefore: () => false });");
        const m = mirror();
        await m.syncTree(["t/", "t/u/", "t/u/translation.rtl.md"]);
        const html = await readFile(page("t/u/translation.rtl.md"), "utf-8");
        expect(html).toContain('url("../../../_fonts/DavidCLM-Medium.otf")');
        expect(html).toContain("font-size: 10pt");
        expect(html).toContain('class="no-page-break-before"');
        expect(html).not.toMatch(/[\uE001-\uE006]/);
        expect((await stat(join(root, "docs/_fonts/DavidCLM-Bold.otf"))).size).toBeGreaterThan(10000);
    });

    test("two files that embed each other settle rather than rebuild one another for ever", async () => {
        await write("a.rtl.md", 'א\n<כלול-בהדפסה מקור="b.rtl.md">');
        await write("b.rtl.md", 'ב\n<כלול-בהדפסה מקור="a.rtl.md">');
        const m = mirror();
        await m.syncTree(["a.rtl.md", "b.rtl.md"]);
        m.scheduleSync("a.rtl.md");
        await sleep(600);
        expect(await readFile(page("a.rtl.md"), "utf-8")).toContain("הפניה מעגלית");
        expect(await m.syncFile("a.rtl.md")).toBe("fresh");
    });

    test("a folder left with no page loses its index, and is removed", async () => {
        await write("a.md", "a");
        await write("x/y/b.md", "b");
        const m = mirror();
        await m.syncTree(["a.md", "x/", "x/y/", "x/y/b.md"]);
        await rm(join(root, "x"), { recursive: true });
        expect(await m.syncTree(["a.md"])).toEqual({ rendered: 0, removed: 1, indexes: 6 });   // in both mirrors root rewritten, x and x/y removed
        expect(existsSync(join(root, "docs/_HTML-FROM-MD/x"))).toBe(false);
        expect(existsSync(join(root, "docs/_HTML-FROM-MD/index.html"))).toBe(true);
    });

    test("the indexes list only the files git tracks - when there is a git to ask", async () => {
        await write("a.md", "a");
        await write("kept/b.md", "b");
        await write("ignored/c.md", "c");
        await write("private.md", "p");
        const tree = ["a.md", "kept/", "kept/b.md", "ignored/", "ignored/c.md", "private.md"];
        const rootIndex = () => readFile(join(root, "docs/_HTML-FROM-MD/index.html"), "utf-8");
        await mirror().syncTree(tree);
        expect(await rootIndex()).toContain("ignored");            // no git: everything

        git("init", "-q");
        await writeFile(join(root, ".gitignore"), "/ignored/\n");
        git("add", "a.md", "kept/b.md");
        await mirror().syncTree(tree);
        expect(await rootIndex()).toContain('href="kept/index.html"');
        expect(await rootIndex()).not.toContain("ignored");
        expect(existsSync(join(root, "docs/_HTML-FROM-MD/ignored/index.html"))).toBe(false);
        expect(await rootIndex()).not.toContain("private");        // new, and not added: its name stays private, too
        expect(existsSync(page("ignored/c.md"))).toBe(true);      // the pages themselves are still made
        expect(existsSync(page("private.md"))).toBe(true);

        git("add", "private.md");
        await mirror().syncTree(tree);
        expect(await rootIndex()).toContain("private");
    });

    test("a file its layout gives no output gets no page - nor, through the PDF mirror, a PDF - and is not listed", async () => {
        await write("a.md", "a");
        await write("tech/b.md", "b");
        await write("x/c.md", "c");
        await writeFile(join(root, ".layout.ts"), 'export default (file: { path: string }) => file.path.startsWith("tech/") ? { output: "none" } : null;');
        const m = mirror();
        await m.syncTree(["a.md", "tech/", "tech/b.md", "x/", "x/c.md"]);
        expect(existsSync(page("tech/b.md"))).toBe(false);
        expect(existsSync(page("a.md"))).toBe(true);
        const index = await readFile(join(root, "docs/_HTML-FROM-MD/index.html"), "utf-8");
        expect(index).not.toContain("tech");
        expect(index).toContain('<li class="file"><a dir="auto" href="a.html">');

        // The layout changes its mind - and the page comes back, and goes again, with no sweep.
        await writeFile(join(root, ".layout.ts"), "export default () => null;");
        await utimes(join(root, ".layout.ts"), new Date(), new Date(Date.now() + 5000));
        m.scheduleSync(".layout.ts");
        await sleep(600);
        expect(existsSync(page("tech/b.md"))).toBe(true);
    });

    test("docs/index.html lists what is directly in docs/ - the two mirrors, and any other page there", async () => {
        await write("a.md", "a");
        await write("docs/viewer.html", "<p>viewer</p>");
        const m = mirror();
        await m.syncTree(["a.md"]);
        const siteIndex = await readFile(join(root, SITE_INDEX_PATH), "utf-8");
        const direct = siteIndex.slice(siteIndex.indexOf("<h2>קבצים בתיקייה</h2>"));
        expect(direct).toContain('href="_HTML-FROM-MD/index.html">_HTML-FROM-MD</a>');
        expect(direct).toContain('href="_PDF-FROM-MD/index.html">_PDF-FROM-MD</a>');
        expect(direct).toContain('href="viewer.html">viewer</a>');
        expect(direct).not.toContain("a.html");                  // no nested list of every page
        expect(siteIndex).not.toContain(">..</a>");

        // Each mirror's trail starts at the site, and its root goes ".." up to it.
        for (const mirrorIndex of ["docs/_HTML-FROM-MD/index.html", "docs/_PDF-FROM-MD/index.html"]) {
            const html = await readFile(join(root, mirrorIndex), "utf-8");
            expect(html).toContain('<nav class="breadcrumbs"><a dir="auto" href="../index.html">פירוש</a> / ');
            expect(html).toContain('<li class="folder up"><a href="../index.html">..</a></li>');
        }
        expect(await readFile(join(root, "docs/_PDF-FROM-MD/index.html"), "utf-8")).toContain('href="a.pdf">a</a>');
        expect(await readFile(join(root, NO_JEKYLL_PATH), "utf-8")).toContain("GitHub Pages");     // or "_" names are not served

        git("init", "-q");
        await writeFile(join(root, ".gitignore"), "*.md\n");       // no page left to list - but viewer.html
        await m.syncTree(["a.md"]);
        expect(existsSync(join(root, "docs/_HTML-FROM-MD/index.html"))).toBe(false);
        expect(await readFile(join(root, SITE_INDEX_PATH), "utf-8")).not.toContain("_HTML-FROM-MD/index.html");
    });
});

describe("folderIndexPages", () => {
    const pages = ["top.html", "פירוש/הקדמה.rtl.html", "פירוש/1-בראשית/b.rtl.html", "פירוש/1-בראשית/a.rtl.html"];
    const indexes = folderIndexPages(pages, "_HTML-FROM-MD");
    const section = (html: string, from: string, to: string) => html.slice(html.indexOf(from), html.indexOf(to));

    test("one for the root and one for every folder", () => {
        expect([...indexes.keys()].sort()).toEqual(["index.html", "פירוש/1-בראשית/index.html", "פירוש/index.html"]);
    });

    test("lists the folder's own subfolders and then its own pages, by their names", () => {
        const direct = section(indexes.get("פירוש/index.html")!, "<h2>קבצים בתיקייה</h2>", "</main>");
        const folderLink = direct.indexOf(`href="1-בראשית/index.html">1-בראשית</a></li>`);
        const fileLink = direct.indexOf(`href="הקדמה.rtl.html">הקדמה</a>`);
        expect(folderLink).toBeGreaterThanOrEqual(0);
        expect(fileLink).toBeGreaterThan(folderLink);
        expect(direct).not.toContain("b.rtl.html");
    });

    test("two pages that would share a name are both shown in full", () => {
        const index = folderIndexPages(["a.html", "a.rtl.html", "b.rtl.html"], "_HTML-FROM-MD").get("index.html")!;
        expect(index).toContain(">a.md</a>");
        expect(index).toContain(">a.rtl.md</a>");
        expect(index).toContain(">b</a>");
    });

    test("a folder holding only folders lists them", () => {
        const index = folderIndexPages(["x/y/a.html"], "_HTML-FROM-MD").get("x/index.html")!;
        expect(section(index, "<h2>קבצים בתיקייה</h2>", "</main>")).toContain('href="y/index.html">y</a>');
    });

    test("and nothing deeper - no nested list of every page under it", () => {
        const index = indexes.get("index.html")!;
        expect(index).toContain('href="פירוש/index.html"');
        expect(index).toContain('href="top.html"');
        expect(index).not.toContain("1-בראשית");
        expect(index).not.toContain("<h2>כל הקבצים");
    });

    test("the root's trail is its name alone, and it has no \"..\"", () => {
        const index = indexes.get("index.html")!;
        expect(index).toContain('<nav class="breadcrumbs"><span dir="auto">_HTML-FROM-MD</span></nav>');
        expect(index).not.toContain(">..</a>");
    });

    test("every other folder starts its list with \"..\"", () => {
        const index = indexes.get("פירוש/1-בראשית/index.html")!;
        const up = '<li class="folder up"><a href="../index.html">..</a></li>';
        expect(index.split(up).length - 1).toBe(1);
        expect(section(index, "<h2>קבצים בתיקייה</h2>", "</main>")).toContain(`<ul class="files">\n${up}`);
    });

    test("a breadcrumb trail leads back up", () => {
        const index = indexes.get("פירוש/1-בראשית/index.html")!;
        expect(index).toContain('<a dir="auto" href="../../index.html">_HTML-FROM-MD</a>');
        expect(index).toContain(`<a dir="auto" href="../index.html">פירוש</a>`);
    });
});

describe("siteIndexPage", () => {
    test("a mirror that lists nothing is left out", () => {
        const html = siteIndexPage("פירוש", [mirrorSummary(["a.html", "x/b.html"], "_HTML-FROM-MD"),
                                              mirrorSummary([], "_PDF-FROM-MD")], ["viewer.html"]);
        expect(html).toContain('href="_HTML-FROM-MD/index.html">_HTML-FROM-MD</a></li>');
        expect(html).not.toContain("_PDF-FROM-MD");
        expect(html).toContain("<title>פירוש</title>");
    });
});

describe("an index", () => {
    test("shows no counts, and has no toggle", () => {
        const plain = folderIndexPages(["a.html"], "_HTML-FROM-MD").get("index.html")!;
        expect(plain).not.toContain('class="count"');
        expect(plain).not.toContain("technical");
    });
});

