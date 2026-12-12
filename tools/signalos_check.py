#!/usr/bin/env python3
"""
SignalOS Zero-Auth Public Readback & AI Search Readiness CLI (signalos_check.py)

Zero external dependencies (Python 3.9+ stdlib only).
Verifies any public URL without cookies or login state:
  1. Unauthenticated HTTP status, redirects, canonical link, and SHA-256 text fingerprint
  2. robots.txt AI crawler access (GPTBot, OAI-SearchBot, PerplexityBot, ClaudeBot, Google-Extended)
  3. llms.txt presence and readability
  4. sitemap.xml presence and URL count (via robots.txt Sitemap:, /sitemap.xml, or /sitemap_index.xml)
  5. JSON-LD structured data (Organization, sameAs, FAQPage, Article, etc.)

Usage:
  python tools/signalos_check.py https://topgeoclaim.com
  python tools/signalos_check.py https://example.com --json

License: MIT (SignalOS by TopGEOClaim - https://topgeoclaim.com)
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import ssl
import sys
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from typing import Any

USER_AGENT = "SignalOS-Readback/1.0 (+https://github.com/topgeoclaim/signalos-playbook)"
AI_BOTS = ["GPTBot", "OAI-SearchBot", "PerplexityBot", "ClaudeBot", "Google-Extended"]


class PageInspector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.title = ""
        self._in_title = False
        self._in_jsonld = False
        self._in_skip = False
        self._jsonld_buf: list[str] = []
        self.jsonld_blocks: list[Any] = []
        self.canonical: str | None = None
        self.meta_description: str | None = None
        self.text_chunks: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        if t == "title":
            self._in_title = True
        elif t in ("script", "style", "noscript"):
            if t == "script" and "ld+json" in attr_map.get("type", "").lower():
                self._in_jsonld = True
                self._jsonld_buf = []
            else:
                self._in_skip = True
        elif t == "link" and "canonical" in attr_map.get("rel", "").lower().split():
            if attr_map.get("href"):
                self.canonical = attr_map["href"].strip()
        elif t == "meta" and attr_map.get("name", "").lower() == "description":
            if attr_map.get("content"):
                self.meta_description = attr_map["content"].strip()

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t == "title":
            self._in_title = False
        elif t == "script" and self._in_jsonld:
            self._in_jsonld = False
            raw = "".join(self._jsonld_buf).strip()
            if raw:
                try:
                    self.jsonld_blocks.append(json.loads(raw))
                except json.JSONDecodeError:
                    self.jsonld_blocks.append({"_parse_error": True})
        elif t in ("script", "style", "noscript"):
            self._in_skip = False

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title += data
        elif self._in_jsonld:
            self._jsonld_buf.append(data)
        elif not self._in_skip:
            stripped = data.strip()
            if stripped:
                self.text_chunks.append(stripped)


def fetch_url(url: str, timeout: int = 12) -> dict[str, Any]:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/xhtml+xml,application/xml,text/plain;q=0.9,*/*;q=0.8",
        },
        method="GET",
    )
    ctx = ssl.create_default_context()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            raw = resp.read(1_500_000)
            charset = resp.headers.get_content_charset() or "utf-8"
            body = raw.decode(charset, errors="replace")
            return {
                "ok": True,
                "status": resp.status,
                "final_url": resp.geturl(),
                "content_type": resp.headers.get("Content-Type", ""),
                "body": body,
            }
    except urllib.error.HTTPError as e:
        return {"ok": False, "status": e.code, "final_url": url, "error": str(e), "body": ""}
    except Exception as e:
        return {"ok": False, "status": None, "final_url": url, "error": str(e), "body": ""}


def parse_robots(robots_text: str) -> dict[str, str]:
    """Check whether each AI crawler is allowed or disallowed in robots.txt."""
    rules: dict[str, list[tuple[str, str]]] = {}
    current_agents: list[str] = []
    for raw_line in robots_text.splitlines():
        line = raw_line.split("#", 1)[0].strip()
        if not line or ":" not in line:
            continue
        key, val = [x.strip() for x in line.split(":", 1)]
        kl = key.lower()
        if kl == "user-agent":
            if current_agents and all(a in rules and rules[a] for a in current_agents):
                current_agents = [val.lower()]
            else:
                current_agents.append(val.lower())
            rules.setdefault(val.lower(), [])
        elif kl in ("disallow", "allow") and current_agents:
            for agent in current_agents:
                rules.setdefault(agent, []).append((kl, val))

    result: dict[str, str] = {}
    for bot in AI_BOTS:
        bot_rules = rules.get(bot.lower()) or rules.get("*", [])
        blocked = any(kind == "disallow" and path in ("/", "/*") for kind, path in bot_rules)
        explicit_allow = any(kind == "allow" and path in ("/", "/*") for kind, path in bot_rules)
        if blocked and not explicit_allow:
            result[bot] = "BLOCKED"
        else:
            result[bot] = "ALLOWED"
    return result


def extract_robots_sitemaps(robots_text: str) -> list[str]:
    """Extract declared Sitemap: URLs from robots.txt."""
    found: list[str] = []
    for raw_line in robots_text.splitlines():
        line = raw_line.split("#", 1)[0].strip()
        if not line or ":" not in line:
            continue
        key, val = line.split(":", 1)
        if key.strip().lower() == "sitemap":
            sitemap_url = val.strip()
            if sitemap_url.startswith(("http://", "https://")) and sitemap_url not in found:
                found.append(sitemap_url)
    return found


def collect_jsonld_signals(blocks: list[Any]) -> tuple[list[str], list[str]]:
    types: set[str] = set()
    same_as: set[str] = set()

    def walk(node: Any) -> None:
        if isinstance(node, list):
            for item in node:
                walk(item)
        elif isinstance(node, dict):
            t = node.get("@type")
            if isinstance(t, str):
                types.add(t)
            elif isinstance(t, list):
                for x in t:
                    if isinstance(x, str):
                        types.add(x)
            sa = node.get("sameAs")
            if isinstance(sa, str):
                same_as.add(sa)
            elif isinstance(sa, list):
                for x in sa:
                    if isinstance(x, str):
                        same_as.add(x)
            for v in node.values():
                if isinstance(v, (dict, list)):
                    walk(v)

    walk(blocks)
    return sorted(types), sorted(same_as)


def audit_site(raw_url: str, timeout: int = 12) -> dict[str, Any]:
    url = raw_url.strip()
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    parsed = urllib.parse.urlparse(url)
    origin = f"{parsed.scheme}://{parsed.netloc}"

    page = fetch_url(url, timeout=timeout)
    effective_url = page["final_url"] if page["ok"] and page.get("final_url") else url
    eff_parsed = urllib.parse.urlparse(effective_url)
    origin = f"{eff_parsed.scheme}://{eff_parsed.netloc}" if eff_parsed.scheme and eff_parsed.netloc else f"{parsed.scheme}://{parsed.netloc}"

    robots = fetch_url(f"{origin}/robots.txt", timeout=timeout)
    llms = fetch_url(f"{origin}/llms.txt", timeout=timeout)

    sitemap_candidates: list[str] = []
    if robots["ok"]:
        sitemap_candidates.extend(extract_robots_sitemaps(robots["body"]))
    for fallback in (f"{origin}/sitemap.xml", f"{origin}/sitemap_index.xml"):
        if fallback not in sitemap_candidates:
            sitemap_candidates.append(fallback)

    sitemap: dict[str, Any] = {"ok": False, "status": None, "final_url": f"{origin}/sitemap.xml", "body": ""}
    sitemap_urls = 0
    for cand in sitemap_candidates:
        resp = fetch_url(cand, timeout=timeout)
        if resp["ok"]:
            count = len(re.findall(r"<loc>", resp["body"], flags=re.IGNORECASE))
            if count > 0:
                sitemap = resp
                sitemap_urls = count
                break
        if sitemap["status"] is None:
            sitemap = resp

    inspector = PageInspector()
    if page["ok"]:
        inspector.feed(page["body"])

    normalized_text = re.sub(r"\s+", " ", " ".join(inspector.text_chunks)).strip()
    sha256_hash = hashlib.sha256(normalized_text.encode("utf-8")).hexdigest()[:16] if normalized_text else None
    jsonld_types, same_as_links = collect_jsonld_signals(inspector.jsonld_blocks)

    bot_status = parse_robots(robots["body"]) if robots["ok"] else {b: "ALLOWED (no robots.txt)" for b in AI_BOTS}
    blocked_bots = [b for b, st in bot_status.items() if st == "BLOCKED"]

    llms_ok = llms["ok"] and llms["status"] == 200 and len(llms["body"].strip()) > 30 and "<html" not in llms["body"][:200].lower()

    score = 0
    checks: list[dict[str, Any]] = []

    def add_check(name: str, passed: bool, pts: int, detail: str) -> None:
        nonlocal score
        if passed:
            score += pts
        checks.append({"check": name, "passed": passed, "points": pts if passed else 0, "max_points": pts, "detail": detail})

    add_check("Zero-Auth HTTP 200", page["ok"] and page["status"] == 200, 20, f"HTTP {page['status']} -> {page['final_url']}")
    add_check("Canonical Tag", bool(inspector.canonical), 10, inspector.canonical or "Missing <link rel='canonical'>")
    add_check("AI Crawlers Allowed (robots.txt)", len(blocked_bots) == 0, 20, "All major AI bots allowed" if not blocked_bots else f"Blocked: {', '.join(blocked_bots)}")
    add_check("llms.txt Present", llms_ok, 15, f"Found ({len(llms['body'].strip())} chars)" if llms_ok else f"Missing or non-text (HTTP {llms['status']})")
    sitemap_path = urllib.parse.urlparse(sitemap["final_url"]).path or "/sitemap.xml"
    add_check("sitemap.xml Present", sitemap["ok"] and sitemap_urls > 0, 15, f"Found {sitemap_path} ({sitemap_urls} <loc> entries)" if sitemap_urls else f"Missing or empty (HTTP {sitemap['status']})")
    add_check("JSON-LD Structured Data", len(jsonld_types) > 0, 10, ", ".join(jsonld_types) if jsonld_types else "No JSON-LD blocks detected")
    add_check("Entity sameAs Links", len(same_as_links) > 0, 10, f"{len(same_as_links)} authority link(s)" if same_as_links else "No sameAs links in JSON-LD")

    return {
        "target": url,
        "final_url": page["final_url"],
        "origin": origin,
        "sitemap_url": sitemap["final_url"] if sitemap_urls else None,
        "score": score,
        "max_score": 100,
        "title": inspector.title.strip(),
        "readback_sha256_16": sha256_hash,
        "word_count": len(normalized_text.split()) if normalized_text else 0,
        "ai_crawlers": bot_status,
        "jsonld_types": jsonld_types,
        "same_as": same_as_links,
        "checks": checks,
    }


def print_report(report: dict[str, Any]) -> None:
    print("=" * 68)
    print(" SignalOS Zero-Auth Readback & AI Readiness Audit")
    print("=" * 68)
    print(f" Target     : {report['final_url']}")
    print(f" Title      : {report['title'] or '(none)'}")
    print(f" Score      : {report['score']} / {report['max_score']}")
    print(f" SHA-256    : {report['readback_sha256_16']} ({report['word_count']} words)")
    print("-" * 68)
    for c in report["checks"]:
        mark = "[PASS]" if c["passed"] else "[FAIL]"
        print(f" {mark} {c['check']:<34} (+{c['points']:>2}/{c['max_points']:<2})  {c['detail']}")
    print("-" * 68)
    if report["same_as"]:
        print(" Entity sameAs links:")
        for link in report["same_as"][:8]:
            print(f"   - {link}")
    print("=" * 68)
    if report["score"] < 90:
        print(" Tip: Fix any [FAIL] items above, then re-run this zero-auth check.")
    else:
        print(" Status: Strong technical AI search readiness.")
    print(" Powered by SignalOS (Self-host free or Managed by https://topgeoclaim.com)")


def main() -> int:
    parser = argparse.ArgumentParser(description="SignalOS Zero-Auth Public Readback & AI Search Readiness CLI")
    parser.add_argument("url", help="Public URL or domain to audit (e.g., https://topgeoclaim.com)")
    parser.add_argument("--json", action="store_true", help="Output structured JSON for CI/CQA pipelines")
    parser.add_argument("--timeout", type=int, default=12, help="HTTP timeout in seconds (default: 12)")
    args = parser.parse_args()

    report = audit_site(args.url, timeout=args.timeout)
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print_report(report)
    return 0 if report["score"] >= 60 else 1


if __name__ == "__main__":
    sys.exit(main())
