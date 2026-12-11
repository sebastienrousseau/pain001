# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Keep docs.pain001.com crawlable without dead or duplicate URLs.

Each retired URL gets a static stub that meta-refreshes to the page that
replaced it and names that page as canonical, so the redirect needs no
zone rule. URLs carry no ``.html``: Workers static assets
(``html_handling`` ``auto-trailing-slash``) answers ``/page.html`` with a
redirect to ``/page``, so canonicals, the sitemap and every link name
``/page`` (``html_link_suffix = ""``) and ``/dir/`` for a directory's
index. Pages a search engine should not index (the
viewcode ``_modules`` sources, the search page and the generated
indexes) carry ``noindex, follow``. ``sitemap.xml`` lists only the
indexable documents, so it never names a stub or a ``noindex`` page.
"""

from __future__ import annotations

import html
import re
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape

# A link to a directory's index page (``evidence/index``, ``../index``):
# the Worker redirects /dir/index to /dir/, so name /dir/ directly.
INDEX_LINK = re.compile(r'href="((?:[^"#:]*/)?)index(#[^"]*)?"')
NOINDEX_PREFIXES = ("_modules/",)
NOINDEX_PAGES = frozenset({"genindex", "py-modindex", "search"})
ROBOTS_META = '<meta name="robots" content="noindex, follow" />\n'


def is_noindex(pagename: str) -> bool:
    """Return True for a page that must stay out of the search index."""
    return pagename in NOINDEX_PAGES or pagename.startswith(NOINDEX_PREFIXES)


def clean_path(pagename: str) -> str:
    """Return the served path of ``pagename``, relative to the site root.

    ``index`` is the root, ``dir/index`` is ``dir/`` and any other page
    is its name without a suffix, the form the Worker serves with a 200.
    """
    if pagename == "index":
        return ""
    if pagename.endswith("/index"):
        return pagename.removesuffix("index")
    return pagename


def page_url(base_url: str, pagename: str) -> str:
    """Return the canonical URL of ``pagename``: the site root for the home.

    Every link to the home page names ``/``, so its canonical and its
    sitemap entry do too; naming ``index.html`` made Search Console
    report the root as a duplicate with a different canonical.
    """
    return base_url + clean_path(pagename)


def target_path(target: str) -> str:
    """Return a redirect target (``page.html#anchor``) as a served path."""
    page, hash_, anchor = target.partition("#")
    return clean_path(page.removesuffix(".html")) + hash_ + anchor


def rewrite_index_links(text: str) -> str:
    """Point every relative link to ``<dir>/index`` at ``<dir>/``."""
    return INDEX_LINK.sub(
        lambda m: f'href="{m.group(1) or "./"}{m.group(2) or ""}"', text
    )


def render_stub(base_url: str, target: str) -> str:
    """Return the HTML of a redirect stub pointing at ``target``."""
    path = target_path(target)
    canonical = html.escape(base_url + path.split("#", 1)[0])
    url = html.escape("/" + path)
    return (
        "<!DOCTYPE html>\n"
        '<html lang="en">\n'
        "  <head>\n"
        '    <meta charset="utf-8" />\n'
        f'    <meta http-equiv="refresh" content="0; url={url}" />\n'
        f'    <link rel="canonical" href="{canonical}" />\n'
        "    <title>This page has moved</title>\n"
        "  </head>\n"
        "  <body>\n"
        f'    <p>This page has moved to <a href="{url}">{url}</a>.</p>\n'
        '    <footer><p>&copy; 2023-2026 <a href="https://sebastienrousseau.com/" rel="author">Sebastien Rousseau</a>. Pain001.</p></footer>\n'
        "  </body>\n"
        "</html>\n"
    )


def render_sitemap(base_url: str, pagenames: list[str]) -> str:
    """Return a sitemap listing the indexable pages in ``pagenames``."""
    urls = sorted(
        page_url(base_url, name) for name in pagenames if not is_noindex(name)
    )
    entries = "".join(
        f"  <url><loc>{escape(url)}</loc></url>\n" for url in urls
    )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{entries}"
        "</urlset>\n"
    )


def check_redirects(
    redirects: dict[str, str], pagenames: set[str]
) -> list[str]:
    """Return a message for each redirect that is shadowed or dangling."""
    problems = []
    for source, target in sorted(redirects.items()):
        if source.removesuffix(".html") in pagenames:
            problems.append(f"{source} is still built; drop its redirect")
        target_page = target.split("#", 1)[0].removesuffix(".html")
        if target_page not in pagenames:
            problems.append(f"{source} -> {target}: target is not built")
    return problems


def _page_context(
    app: Any, pagename: str, templatename: str, context: dict, doctree: Any
) -> None:
    if is_noindex(pagename):
        context["metatags"] = context.get("metatags", "") + ROBOTS_META
        # A noindex page that names itself canonical sends mixed signals.
        context["pageurl"] = None
    else:
        context["pageurl"] = page_url(app.config.html_baseurl, pagename)


def _write_outputs(app: Any, exception: Exception | None) -> None:
    if exception is not None or app.builder.format != "html":
        return
    base_url = app.config.html_baseurl
    outdir = Path(app.outdir)
    pagenames = set(app.env.found_docs)
    redirects = app.config.search_hygiene_redirects
    problems = check_redirects(redirects, pagenames)
    if problems:
        raise RuntimeError("; ".join(problems))
    for page in outdir.rglob("*.html"):
        text = page.read_text(encoding="utf-8")
        rewritten = rewrite_index_links(text)
        if rewritten != text:
            page.write_text(rewritten, encoding="utf-8")
    for source, target in redirects.items():
        stub = outdir / source
        stub.parent.mkdir(parents=True, exist_ok=True)
        stub.write_text(render_stub(base_url, target), encoding="utf-8")
    sitemap = render_sitemap(base_url, sorted(pagenames))
    (outdir / "sitemap.xml").write_text(sitemap, encoding="utf-8")


def setup(app: Any) -> dict[str, Any]:
    """Register the redirect map, the noindex hook and the outputs."""
    app.add_config_value("search_hygiene_redirects", {}, "html")
    app.connect("html-page-context", _page_context)
    app.connect("build-finished", _write_outputs)
    return {"parallel_read_safe": True, "parallel_write_safe": True}
