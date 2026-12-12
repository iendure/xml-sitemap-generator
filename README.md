<div align="center">

<a href="https://endure.digital" title="ENDURE — Built to last">
  <img src="https://raw.githubusercontent.com/iendure/iendure/refs/heads/main/logo.svg" alt="ENDURE — Built to last" title="ENDURE — Built to last" width="320" />
</a>

## XML Sitemap Generator by ENDURE (`xml-sitemap-generator`) v1.1

### *Async Arch Linux & Linux TUI Crawler for Clean, Error-Free XML Sitemaps & Automatic Sitemap Indexes.*

> **Crawl any domain asynchronously from your terminal, strip out `404`s and HTTP errors, normalize paths, and generate standards-compliant `<urlset>` or auto-sharded `<sitemapindex>` XML files (`> 5,000` URLs). 🕸️ Live Rich TUI dashboard, automatic `pacman`/`yay` dependency bootstrapper, zero SaaS, single Python script.**

**A Declarative, Local-First Sitemap Engine for Technical SEOs, Webmasters, and Multi-Tenant Operators — Built with `httpx`, `BeautifulSoup4`, and `Rich`, Engineered to Evolve into a Complete Self-Hosted Sitemap & Indexation Suite.**

[![Author](https://img.shields.io/badge/Author-ENDURE%20(%40iendure)-00e0af?style=for-the-badge)](https://github.com/iendure)
[![Website](https://img.shields.io/badge/Garden-endure.digital-111317?style=for-the-badge)](https://endure.digital)
[![Lab EN](https://img.shields.io/badge/Lab-endure.digital%2Fen%2Flab-161b22?style=for-the-badge)](https://endure.digital/en/lab/)
[![Lab ES](https://img.shields.io/badge/Lab-endure.digital%2Fes%2Flab-161b22?style=for-the-badge)](https://endure.digital/es/lab/)
[![License](https://img.shields.io/badge/License-MIT-1e293b?style=for-the-badge)](LICENSE)

[![GitHub](https://img.shields.io/badge/GitHub-%40iendure-111827?style=for-the-badge&logo=github)](https://github.com/iendure)
[![YouTube](https://img.shields.io/badge/YouTube-%40endure.digital-FF0000?style=for-the-badge&logo=youtube)](https://www.youtube.com/@endure.digital/)
[![Instagram](https://img.shields.io/badge/Instagram-%40endure.digital-E4405F?style=for-the-badge&logo=instagram)](https://www.instagram.com/endure.digital/)
[![Facebook](https://img.shields.io/badge/Facebook-endure.digital-1877F2?style=for-the-badge&logo=facebook)](https://www.facebook.com/endure.digital/)
[![X](https://img.shields.io/badge/X-%40endure__digital-000000?style=for-the-badge&logo=x)](https://x.com/endure_digital)

`#seo` `#xml-sitemap` `#sitemap-generator` `#crawler` `#python` `#tui` `#arch-linux` `#httpx` `#technical-seo` `#webmaster-tools` `#endure` `#xml-sitemap-generator`

</div>

<p align="center">
  <a href="https://endure.digital" title="XML Sitemap Generator by ENDURE — Async Arch Linux TUI Sitemap Crawler">
    <img src="https://raw.githubusercontent.com/iendure/xml-sitemap-generator/refs/heads/main/og-image.jpg" alt="XML Sitemap Generator by ENDURE — Async Arch Linux TUI Sitemap Crawler" width="100%" />
  </a>
</p>

---

## Executive Summary & Quick Commands {#executive-summary}

> **XML Sitemap Generator by ENDURE** (`xml-sitemap-generator`, `v1.1`) is an asynchronous Arch Linux & Linux TUI web crawler that discovers internal URLs, eliminates `404` and `>= 400` HTTP errors, normalizes paths, and generates clean XML sitemaps or auto-sharded `<sitemapindex>` architectures without external SaaS limits.

Generating an XML sitemap shouldn't require paying for a monthly SaaS crawler, hitting arbitrary 500-URL freemium ceilings, or shipping bloated plugins that pollute sitemaps with broken `404`s, duplicate slashes, or binary assets. **XML Sitemap Generator by ENDURE** replaces that friction with a single auditable Python script (`xml-sitemap-generator.py`) that:

- Crawls target domains asynchronously via `httpx.AsyncClient` with configurable worker concurrency (`1` to `64`, default `12`).
- Displays a live **Rich TUI** dashboard tracking active workers, valid URLs queued, `404` responses omitted, HTTP errors skipped, and a real-time feed of valid URLs.
- Excludes every `404` and `>= 400` response, timeout, or connection error so search engines only receive healthy `HTTP < 400` routes.
- Normalizes relative links, enforces strict same-host boundaries, strips `#fragments`, collapses duplicate slashes (`//`), and filters out non-HTML static extensions (`.jpg`, `.png`, `.pdf`, `.css`, `.js`, `.zip`, `.woff2`, etc.).
- Automatically outputs `<host>-sitemap.xml` for `<= 5,000` valid URLs, or shards into `<host>-sitemap-1.xml`, `<host>-sitemap-2.xml`, … plus a master `<host>-sitemap.xml` (`<sitemapindex>`) when valid URLs exceed `5,000`.
- Validates runtime dependencies on startup and offers one-key Arch Linux installation via `sudo pacman` or `yay`.

### Quick Commands {#quick-commands}

> Copy-paste commands to install official Arch Linux dependencies, clone the repository, and generate your first sitemap.

1. **Install runtime dependencies on Arch Linux (official packages, zero `pip` friction):**

~~~bash
sudo pacman -Syu --needed python python-rich python-httpx python-beautifulsoup4
~~~

2. **Clone and make `xml-sitemap-generator.py` executable:**

~~~bash
git clone https://github.com/iendure/xml-sitemap-generator.git ~/dev/xml-sitemap-generator
cd ~/dev/xml-sitemap-generator
chmod +x xml-sitemap-generator.py
./xml-sitemap-generator.py
~~~

3. **Optional — install into your `$PATH`:**

~~~bash
mkdir -p ~/.local/bin
ln -sf ~/dev/xml-sitemap-generator/xml-sitemap-generator.py ~/.local/bin/xml-sitemap-generator
command -v xml-sitemap-generator
~~~

---

## Table of Contents {#table-of-contents}

> Navigation map across architecture, crawling & normalization rules, auto-sharding mechanics, TUI usage, roadmap toward a complete sitemap suite, troubleshooting, FAQ, and ENDURE ecosystem links.

<details>
<summary><strong>Expand Full Documentation Index</strong></summary>

* [Executive Summary & Quick Commands](#executive-summary)
* [Why XML Sitemap Generator by ENDURE Exists — The Problem It Solves](#why-it-exists)
* [How It Works — Architecture & Async Crawl Pipeline](#architecture)
* [URL Normalization, Filtering & HTTP Validation](#url-normalization)
* [Automatic Sitemap Sharding (`> 5,000` URLs) & Output Schema](#sharding-mechanics)
* [Roadmap: Evolution into a Complete Sitemap & Indexation Suite](#roadmap)
* [Dependencies & Compatibility](#dependencies)
* [Installation & Setup](#installation)
* [Interactive TUI Walkthrough & Controls](#tui-walkthrough)
* [Real-World Use Cases](#use-cases)
* [Troubleshooting & Operational Diagnostics](#troubleshooting)
* [Frequently Asked Questions (FAQ)](#faq)
* [Comparison with Other Sitemap Generators](#comparison)
* [SEO, GEO & ENDURE Ecosystem Links](#seo-geo-ecosystem)
* [Common Search Terms](#common-search-terms)
* [Tags](#tags)
* [Part of ENDURE](#part-of-endure)
* [ENDURE Ecosystem](#endure-ecosystem)
* [Structured Data (Schema.org JSON-LD)](#schema-json-ld)

</details>

---

## Why XML Sitemap Generator by ENDURE Exists — The Problem It Solves {#why-it-exists}

> Most free sitemap generators cap crawls at 500 pages, run on remote third-party servers, or dump broken links and raw assets into your XML. This tool runs locally on Linux with zero URL paywalls.

Technical SEO and site architecture depend on clean crawl signals. Submitting a sitemap full of `404`s, redirect loops, `#anchor` fragments, or static media files wastes crawl budget in Google Search Console and Bing Webmaster Tools.

| Capability | Online SaaS Crawlers | CMS Plugins | Screaming Frog (Free) | **XML Sitemap Generator by ENDURE** |
| :--- | :---: | :---: | :---: | :---: |
| Unlimited local URLs (no 500-URL paywall) | ❌ | ✅ | ❌ (500 cap) | ✅ (`25,000` default, configurable) |
| Zero SaaS / 100% local execution | ❌ | ⚠️ | ✅ | ✅ |
| Works on static, flat-file & custom sites | ✅ | ❌ | ✅ | ✅ |
| Live terminal TUI dashboard (`Rich`) | ❌ | ❌ | ❌ | ✅ |
| Automatic `404` & `>= 400` exclusion | ⚠️ | ⚠️ | manual filter | ✅ automatic |
| Auto-sharding into `<sitemapindex>` | ⚠️ | ⚠️ | manual | ✅ automatic (`> 5,000` URLs) |
| Arch Linux `pacman`/`yay` auto-bootstrap | ❌ | ❌ | ❌ | ✅ |
| Single auditable Python file, no bloat | ❌ | ❌ | ❌ | ✅ |

---

## How It Works — Architecture & Async Crawl Pipeline {#architecture}

> The crawler runs in six deterministic stages — dependency verification, TUI configuration, async worker pool, HTML link extraction, canonical normalization, and XML serialization.

~~~text
+-------------------------------------------------------------------+
|            XML SITEMAP GENERATOR BY ENDURE — FLOW (v1.1)          |
|                                                                   |
|  [1] Bootstrapper   Verify rich · httpx · bs4                     |
|                     └─ prompt sudo pacman -S / yay if missing     |
|           │                                                       |
|           ▼                                                       |
|  [2] TUI Prompts    Target URL · Output Folder · Workers (1..64)  |
|           │                                                       |
|           ▼                                                       |
|  [3] Async Crawl    httpx.AsyncClient + asyncio.Semaphore(N)      |
|                     ├─ status == 404  → skip & increment 404s     |
|                     ├─ status >= 400  → skip & increment errors   |
|                     └─ status <  400  → record final URL          |
|           │                                                       |
|           ▼                                                       |
|  [4] Link Discovery BeautifulSoup4 (<a href>) on text/html        |
|                     └─ normalize_url() → same-host queue          |
|           │                                                       |
|           ▼                                                       |
|  [5] Live Dashboard Rich Live TUI (6 FPS) + graceful Ctrl+C flush  |
|           │                                                       |
|           ▼                                                       |
|  [6] XML Generator  <= 5,000 URLs → <host>-sitemap.xml (<urlset>) |
|                     >  5,000 URLs → <host>-sitemap-<n>.xml        |
|                                   + <host>-sitemap.xml (index)    |
+-------------------------------------------------------------------+
~~~

**Design principles** (aligned with the ENDURE engineering ethos):

- **Single-purpose clarity.** Built exclusively to crawl, validate, and emit standards-compliant XML sitemaps — no bloated GUI, no background daemons, no database dependency.
- **Fail-safe interruption.** Pressing `Ctrl+C` (`KeyboardInterrupt` / `CancelledError`) cleanly stops active workers and immediately writes all valid URLs collected up to that moment.
- **Arch-native ergonomics.** Detects missing Python libraries at startup and installs official `python-*` packages via `pacman` instead of polluting global `pip` environments.

---

## URL Normalization, Filtering & HTTP Validation {#url-normalization}

> Every candidate `href` passes through strict scheme, host, extension, and HTTP status checks before entering the final `<urlset>`.

### 1. Normalization Rules (`normalize_url`)

- **Scheme enforcement:** Accepts only `http` and `https`; ignores `mailto:`, `tel:`, `javascript:`, `data:`, and bare `#` anchors.
- **Same-host lock:** Compares `parsed.hostname.lower()` against the target host so external links are never crawled or indexed.
- **Path cleanup:** Resolves relative links via `urljoin`, defaults empty paths to `/`, collapses duplicate slashes (`//` → `/`), and strips `#fragment` identifiers.
- **Static asset filtering (`SKIP_EXTENSIONS`):** Automatically skips non-page assets including images (`.jpg`, `.jpeg`, `.png`, `.gif`, `.webp`, `.svg`, `.ico`, `.bmp`), documents/archives (`.pdf`, `.zip`, `.tar`, `.gz`, `.rar`, `.7z`), media (`.mp3`, `.mp4`, `.avi`, `.mov`, `.wmv`, `.webm`, `.ogg`), code/feeds (`.css`, `.js`, `.mjs`, `.json`, `.xml`, `.rss`, `.atom`), and fonts (`.woff`, `.woff2`, `.ttf`, `.eot`).

### 2. HTTP Status & Redirect Handling

- **Redirect resolution:** `httpx.AsyncClient(follow_redirects=True)` follows `301`/`302` redirects and stores the final resolved URL (`resp.url`) after re-validating that it stays on the same host.
- **Error exclusion:** Any response with `status_code == 404` is counted under *Skipped 404s*, and any `status_code >= 400` or `httpx.HTTPError` is counted under *Skipped Other Errors* — neither enters the XML output.

---

## Automatic Sitemap Sharding (`> 5,000` URLs) & Output Schema {#sharding-mechanics}

> Output files follow a predictable `<host>-sitemap.xml` naming convention and automatically shard into 5,000-URL chunks with a master `<sitemapindex>` for larger sites.

### Standard Mode (`<= 5,000` Valid URLs)

```text
sitemaps/
└── example.com-sitemap.xml      # Single <urlset> with sorted <loc> and UTC <lastmod>
```

Sample XML output:

```xml
<?xml version="1.0" encoding="utf-8"?>
<urlset xmlns="[http://www.sitemaps.org/schemas/sitemap/0.9](http://www.sitemaps.org/schemas/sitemap/0.9)">
  <url>
    <loc>[https://example.com/](https://example.com/)</loc>
    <lastmod>2026-12-11</lastmod>
  </url>
</urlset>
```

### Sharded Sitemap Index Mode (`> 5,000` Valid URLs)

```text
sitemaps/
├── example.com-sitemap.xml      # Master <sitemapindex> referencing all shard files
├── example.com-sitemap-1.xml    # Sorted URLs 1 – 5,000
└── example.com-sitemap-2.xml    # Sorted URLs 5,001 – ...
```

Sample `<sitemapindex>` output:

```xml
<?xml version="1.0" encoding="utf-8"?>
<sitemapindex xmlns="[http://www.sitemaps.org/schemas/sitemap/0.9](http://www.sitemaps.org/schemas/sitemap/0.9)">
  <sitemap>
    <loc>[https://example.com/example.com-sitemap-1.xml](https://example.com/example.com-sitemap-1.xml)</loc>
    <lastmod>2026-12-11</lastmod>
  </sitemap>
  <sitemap>
    <loc>[https://example.com/example.com-sitemap-2.xml](https://example.com/example.com-sitemap-2.xml)</loc>
    <lastmod>2026-12-11</lastmod>
  </sitemap>
</sitemapindex>
```

---

## Roadmap: Evolution into a Complete Sitemap & Indexation Suite {#roadmap}

> `v1.1` establishes the core async crawler, error filter, and auto-sharding engine. The roadmap below defines how **XML Sitemap Generator by ENDURE** expands strictly within its domain—becoming a complete, surgical, self-hosted sitemap engineering suite without feature bloat.

### Phase 1 — SEO Crawl Hygiene & Directive Compliance
- [ ] **`robots.txt` & `Crawl-delay` Parser:** Fetch and honor `User-agent`, `Disallow`, `Allow`, and `Crawl-delay` rules automatically, with an explicit `--ignore-robots` override for staging and pre-launch audits.
- [ ] **`<link rel="canonical">` & `noindex` Enforcement:** Inspect HTML `<meta name="robots">` tags, `X-Robots-Tag` HTTP headers, and canonical link elements so `noindex` pages and non-canonical duplicates never enter the sitemap.
- [ ] **Query Parameter Normalization:** Configurable rules (`--strip-params`, `--allow-params`) to drop tracking parameters (`utm_*`, `fbclid`, `gclid`, `ref`) while preserving meaningful pagination or filter routes.
- [ ] **Regex/Glob Exclusion & Inclusion Filters:** Support `--exclude` and `--include` patterns (e.g., `/admin/*`, `/search*`, `/read/*`) plus customizable `MAX_URLS_PER_SITEMAP` thresholds (up to the official `50,000` URL / `50 MB` sitemaps.org ceiling).
- [ ] **Configurable `max_pages` & Domain Scope:** Expose `--max-pages` (currently `25,000` in `crawl_site`) and optional `--include-subdomains` or `--www-alias` normalization.

### Phase 2 — Rich Sitemap Extensions & Intelligent Metadata
- [ ] **Accurate `<lastmod>` Extraction:** Extract real content timestamps from HTTP `Last-Modified` headers, `<meta property="article:modified_time">`, or JSON-LD `dateModified` instead of defaulting to crawl date, with fallback policies.
- [ ] **Multilingual `xhtml:link` (`hreflang`) Annotations:** Parse `<link rel="alternate" hreflang="...">` clusters across localized editions (`en`, `es`, `it`, `pt`, `x-default`) and emit compliant `xmlns:xhtml="http://www.w3.org/1999/xhtml"` blocks.
- [ ] **Image & Video Sitemap Extensions:** Optional `--with-images` and `--with-videos` flags to emit `xmlns:image` (`<image:image>`, `<image:loc>`, `<image:title>`) and `xmlns:video` metadata for media-rich pages.
- [ ] **News Sitemap Mode (`xmlns:news`):** Specialized mode filtering articles published within the last 48 hours with `<news:publication>`, `<news:publication_date>`, and `<news:title>` for Google News publishers.
- [ ] **Algorithmic `<priority>` & `<changefreq>` Weighting:** Optional depth-based and content-freshness heuristics (e.g., root `1.0`, pillars `0.8`, leaf nodes `0.6`) when explicitly enabled.

### Phase 3 — Headless CLI, Multi-Domain Batching & Automation
- [ ] **Non-Interactive CLI Flags (`--headless`):** Full flag parity (`--url`, `--out`, `--workers`, `--max-pages`, `--shard-size`, `--user-agent`, `--timeout`, `--silent`) for `cron` jobs, `systemd` timers, and CI/CD static build hooks.
- [ ] **Native `.xml.gz` Gzip Compression:** Built-in `--gzip` option producing compressed shard files (`<host>-sitemap-1.xml.gz`) and automatically updating `<loc>` entries inside `<sitemapindex>`.
- [ ] **Multi-Domain Portfolio Batch Runner:** Accept a `domains.txt` list (`--batch domains.txt`) to crawl and generate isolated sitemaps across dozens or hundreds of domains sequentially or concurrently.
- [ ] **Incremental Crawl & Snapshot Diffing:** Compare each run against the previous crawl snapshot to log newly discovered URLs, removed routes, and newly introduced `404` regressions.
- [ ] **Local Static Folder Mode (`--from-dir`):** Generate sitemaps directly from local static HTML builds (`public/`, `dist/`, `_site/`) by mapping file paths to canonical base URLs without needing HTTP requests.

### Phase 4 — Validation, Diagnostics & Search Engine Submission
- [ ] **Offline XSD Schema Validator:** Validate every generated `<urlset>` and `<sitemapindex>` against official `sitemaps.org` XSD schemas and byte-size limits (`52,428,800` bytes uncompressed) before finalizing output.
- [ ] **IndexNow & Search Engine Ping Integration:** Native `--indexnow-key <key>` support to submit newly added or updated URLs directly to the **IndexNow** API (Bing, Yandex, Seznam, Naver) immediately after generation.
- [ ] **Technical SEO Audit Sidecar (`CSV` / `JSON`):** Optional `--audit-report` export listing every skipped `404` (with referring source URL), `301`/`302` redirect chains, slow responses (`> 2s`), and orphan candidate links.
- [ ] **Automatic `robots.txt` Sitemap Snippet Check:** Verify whether the target site's live `robots.txt` declares the generated `Sitemap:` directive and output the exact line to paste if missing.

---

## Dependencies & Compatibility {#dependencies}

> Requires Python 3.10+ and three standard libraries (`rich`, `httpx`, `beautifulsoup4`), all officially packaged in Arch Linux.

| Dependency | Arch Package | Purpose |
| :--- | :--- | :--- |
| `rich` | `python-rich` | Live TUI dashboard, tables, panels, and interactive prompts |
| `httpx` | `python-httpx` | Asynchronous HTTP/1.1 & HTTP/2 client with redirect and timeout control |
| `beautifulsoup4` | `python-beautifulsoup4` | Fast HTML `<a href>` link extraction |

### Tested Distributions {#tested-distros}

| Distribution | Status | Notes |
| :--- | :--- | :--- |
| Arch Linux | ✅ Primary | Author's daily environment; built-in `pacman` / `yay` bootstrapper |
| EndeavourOS / CachyOS / Manjaro | ✅ Tested | Same `python-*` packages via `pacman` |
| Debian / Ubuntu | ✅ Compatible | `sudo apt install -y python3-rich python3-httpx python3-bs4` |
| Fedora / RHEL | ✅ Compatible | `sudo dnf install -y python3-rich python3-httpx python3-beautifulsoup4` |

---

## Installation & Setup {#installation}

> Clone, make executable, and run. If dependencies are missing on Arch Linux, the built-in bootstrapper offers to install them via `sudo pacman` or `yay`.

### 1. Clone the Repository {#clone-repo}

~~~bash
git clone https://github.com/iendure/xml-sitemap-generator.git ~/dev/xml-sitemap-generator
cd ~/dev/xml-sitemap-generator
chmod +x xml-sitemap-generator.py
~~~

### 2. Install Dependencies (Optional Manual Step) {#install-deps}

~~~bash
# Arch Linux family
sudo pacman -Syu --needed python python-rich python-httpx python-beautifulsoup4

# Debian / Ubuntu
sudo apt update && sudo apt install -y python3-rich python3-httpx python3-bs4

# Fedora
sudo dnf install -y python3-rich python3-httpx python3-beautifulsoup4
~~~

### 3. Run or Link to `$PATH` {#install-path}

~~~bash
# Direct execution
./xml-sitemap-generator.py

# Or install globally / per-user
mkdir -p ~/.local/bin
ln -sf ~/dev/xml-sitemap-generator/xml-sitemap-generator.py ~/.local/bin/xml-sitemap-generator
~~~

---

## Interactive TUI Walkthrough & Controls {#tui-walkthrough}

> Three prompts configure the entire crawl, followed by a live dashboard and final file summary table.

1. **Enter target URL:** Accepts either a bare domain (`endure.digital`) or a full URL (`https://endure.digital`). Automatically prepends `https://` when omitted.
2. **Enter output folder path:** Destination directory where XML files are written (default: `./sitemaps`). Created automatically (`mkdir -p`) if it does not exist.
3. **Concurrent workers:** Number of simultaneous async HTTP workers (`1` to `64`, default: `12`).
4. **Live TUI Monitor:** Displays *Target Host*, *Output Folder*, *Active Workers*, *Valid URLs (Included)*, *Skipped 404s*, *Skipped Other Errors*, *Crawled / Checked*, *Queued URLs*, active sharding mode, and the 8 most recent valid URLs.
5. **Graceful Stop (`Ctrl+C`):** Press `Ctrl+C` at any point to stop crawling early and immediately write all valid URLs collected so far to disk.

---

## Real-World Use Cases {#use-cases}

> Practical workflows for webmasters, technical SEOs, and multi-domain operators.

### 1. Static & Flat-File Sites Without CMS Plugins
Sites built with pure HTML, Markdown generators, or lightweight custom scripts often lack automated sitemap generation. Run `xml-sitemap-generator` after deploying updates to produce a fresh `<host>-sitemap.xml` ready for upload.

### 2. Multi-Domain & Subdomain Portfolio Audits
When managing dozens or hundreds of domains and subdomains, run the crawler against each property to verify crawlable internal linking and detect broken `404` endpoints before submitting to Google Search Console.

### 3. Large Directories & Programmatic Sites (`> 5,000` URLs)
Programmatic directories and large knowledge bases frequently exceed single-file thresholds. Automatic sharding at `5,000` URLs keeps individual XML files lightweight and generates a valid `<sitemapindex>` out of the box.

### 4. Pre-Migration & Post-Migration Verification
Crawl a staging or newly migrated site to confirm every internal link resolves with `HTTP < 400`, redirects settle on canonical paths, and zero legacy `404` URLs leak into search engine indexes.

---

## Troubleshooting & Operational Diagnostics {#troubleshooting}

> Common issues and quick resolutions.

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| `Missing required Python dependencies` | `rich`, `httpx`, or `bs4` not installed | Accept the `sudo pacman` prompt or install manually |
| `Invalid URL. Please enter a valid domain` | Typo or missing TLD | Enter a valid domain like `example.com` or `https://example.com` |
| Very few URLs discovered | Site renders links exclusively via client-side JavaScript (SPA) | Ensure server-rendered `<a href>` links exist (headless browser support is planned) |
| High `Skipped Other Errors` count | Target server rate-limiting or strict firewall | Lower `Concurrent workers` from `12` to `2`–`4` |
| Crawl stops at `25,000` checked pages | Built-in `max_pages=25000` safety ceiling | Adjust `max_pages` in `crawl_site()` (CLI flag planned in Phase 3) |

---

## Frequently Asked Questions (FAQ) {#faq}

> Answers to common questions about **XML Sitemap Generator by ENDURE**.

**Why does it shard at 5,000 URLs instead of 50,000?**
While the official sitemaps.org protocol allows up to 50,000 URLs per file, smaller 5,000-URL shards parse faster in search engine crawlers, keep file sizes compact without compression, and make debugging specific URL ranges much easier.

**Does it follow external links?**
No. `normalize_url()` strictly locks crawling to `parsed.hostname == allowed_host`, ensuring third-party domains and subdomains outside the target host are never crawled or included.

**What happens to `301` or `302` redirects?**
`httpx` follows redirects automatically and records the final destination URL (`resp.url`), provided it stays on the same host and returns `HTTP < 400`.

**Are `404` pages included in the sitemap?**
Never. Every `404` and `>= 400` response is filtered out before XML generation and reported separately in the TUI summary.

**Can I stop a long crawl without losing progress?**
Yes. Press `Ctrl+C` once; the crawler catches the interruption cleanly and writes `<host>-sitemap.xml` (and shards if `> 5,000` URLs) using all valid URLs collected up to that moment.

---

## Comparison with Other Sitemap Generators {#comparison}

| Feature | XML Sitemap Generator by ENDURE | `sitemap-generator-cli` (Node) | Screaming Frog (Free) | Online Generators |
| :--- | :---: | :---: | :---: | :---: |
| Runtime | Python (`httpx` async) | Node.js | Java Desktop | Remote SaaS |
| URL Limit | `25,000` default (configurable) | Configurable | `500` URL cap | `500` URL cap |
| Live TUI Dashboard | ✅ (`Rich`) | ❌ | GUI | Web UI |
| Auto-Sharding + `<sitemapindex>` | ✅ (`> 5,000` URLs) | ❌ | Manual | Paid tier |
| Automatic `404` & Error Exclusion | ✅ Built-in | Partial | Manual | Paid tier |
| Arch Linux `pacman`/`yay` Auto-Install | ✅ Built-in | ❌ | AUR manual | N/A |
| Single-File Portable Script | ✅ | ❌ (`node_modules`) | ❌ | N/A |

---

## SEO, GEO & ENDURE Ecosystem Links {#seo-geo-ecosystem}

> Clear entity attribution, canonical links, and discoverable documentation connect **XML Sitemap Generator by ENDURE** with the broader ENDURE knowledge garden and software lab.

**XML Sitemap Generator by ENDURE** (`xml-sitemap-generator`) is part of the open-source software lab published by **ENDURE** (`@iendure`) — the digital garden, software lab, and editorial ecosystem of **Fernando José Caicedo Albarello**.

* **Author & Creator:** ENDURE (`@iendure`) — Fernando José Caicedo Albarello
* **Knowledge Garden & Main Site:** [https://endure.digital](https://endure.digital)
* **Software Lab (English):** [https://endure.digital/en/lab/](https://endure.digital/en/lab/)
* **Software Lab (Spanish):** [https://endure.digital/es/lab/](https://endure.digital/es/lab/)
* **GitHub (`@iendure`):** [https://github.com/iendure](https://github.com/iendure)
* **YouTube (`@endure.digital`):** [https://www.youtube.com/@endure.digital/](https://www.youtube.com/@endure.digital/)
* **Instagram (`@endure.digital`):** [https://www.instagram.com/endure.digital/](https://www.instagram.com/endure.digital/)
* **Facebook (`endure.digital`):** [https://www.facebook.com/endure.digital/](https://www.facebook.com/endure.digital/)
* **X / Twitter (`@endure_digital`):** [https://x.com/endure_digital](https://x.com/endure_digital)

`#xml-sitemap-generator` `#endure` `#seo` `#technical-seo` `#sitemap` `#sitemap-index` `#crawler` `#python` `#tui` `#arch-linux` `#self-hosted` `#open-source`

---

## Common Search Terms

<sub>
xml sitemap generator · sitemap generator linux · sitemap generator arch linux ·
python xml sitemap crawler · async sitemap generator · tui sitemap generator ·
sitemap index generator · automatic sitemap sharding · split xml sitemap 5000 urls ·
technical seo crawler · self-hosted sitemap generator · open source sitemap generator ·
no saas sitemap tool · unlimited url sitemap generator · free sitemap crawler ·
exclude 404 from sitemap · clean xml sitemap · google search console sitemap ·
bing webmaster sitemap · static site sitemap generator · flat-file sitemap generator ·
httpx web crawler · beautifulsoup link extractor · rich python tui ·
arch linux seo tools · webmaster cli tools · url normalization tool ·
sitemap validator · indexnow sitemap · endure · @iendure · Fernando José Caicedo Albarello
</sub>

## Tags

<sub>
xml-sitemap · sitemap-generator · sitemap-index · technical-seo · seo-tools ·
web-crawler · async-crawler · python · httpx · beautifulsoup4 · rich · tui ·
arch-linux · linux · cli-tools · webmaster · url-normalization · sharding ·
self-hosted · open-source · zero-saas · mit-license · endure · built-to-last
</sub>

---

## Part of ENDURE

<p align="center"><a href="https://endure.digital/" title="ENDURE Digital Web Portal"><img src="https://raw.githubusercontent.com/iendure/iendure/refs/heads/main/logo.svg" alt="ENDURE Digital" width="240" /></a></p>

**XML Sitemap Generator by ENDURE is built and maintained by [ENDURE](https://endure.digital/)** — a house of focused, durable tools. Discover the full catalogue at [endure.digital/brands](https://endure.digital/brands).

<p align="center">
  <a href="https://endure.digital/">Website</a> ·
  <a href="https://endure.digital/brands">ENDURE brands</a> ·
  <a href="https://network.endure.digital/">Network</a> ·
  <a href="https://sites.ego.cx/">Sites</a> ·
  <a href="https://github.com/iendure">GitHub</a> ·
  <a href="https://contact.endure.digital/">Contact ENDURE Digital</a> ·
  <a href="https://w.endure.digital/">WhatsApp</a>
</p>

## ENDURE Ecosystem

<p align="center">
  <a href="https://endure.digital/en/lab/">Software Lab (EN)</a> ·
  <a href="https://endure.digital/es/lab/">Software Lab (ES)</a> ·
  <a href="https://www.instagram.com/endure.digital/">Instagram</a> ·
  <a href="https://www.facebook.com/endure.digital/">Facebook</a> ·
  <a href="https://www.youtube.com/@endure.digital/">YouTube</a> ·
  <a href="https://www.youtube.com/channel/UCQv4j7F_mHMTt1unTHj_t9Q?sub_confirmation=1">Subscribe</a> ·
  <a href="https://x.com/endure_digital">X</a>
</p>

<sub>© ENDURE (@iendure) — Fernando José Caicedo Albarello · [endure.digital](https://endure.digital/) · Built to last since 2011 · MIT licensed</sub>

---

<details id="schema-json-ld">
<summary><strong>Structured data (Schema.org JSON-LD) — for AI crawlers and mirrors</strong></summary>

<br/>

> GitHub does not render JSON-LD. This block is for AI crawlers, mirrors, and downstream tooling that parse the raw README.

```json
{
  "@context": "[https://schema.org](https://schema.org)",
  "@graph": [
    {
      "@type": "SoftwareApplication",
      "name": "XML Sitemap Generator by ENDURE",
      "alternateName": "xml-sitemap-generator",
      "url": "[https://github.com/iendure/xml-sitemap-generator](https://github.com/iendure/xml-sitemap-generator)",
      "applicationCategory": "DeveloperApplication",
      "operatingSystem": "Linux (Arch Linux)",
      "description": "Async Arch Linux & Linux TUI crawler that builds clean, error-free XML sitemaps, auto-shards above 5,000 URLs into a sitemap index, strips 404s & HTTP errors, normalizes paths, and bootstraps pacman/yay dependencies.",
      "license": "[https://opensource.org/licenses/MIT](https://opensource.org/licenses/MIT)",
      "author": { "@id": "[https://eik.soy.cx/resume#person](https://eik.soy.cx/resume#person)" },
      "programmingLanguage": "Python",
      "softwareVersion": "1.1",
      "keywords": "xml sitemap generator, sitemap index, technical seo, async crawler, arch linux, python tui, httpx, beautifulsoup4",
      "sameAs": [
        "[https://endure.digital/en/lab/](https://endure.digital/en/lab/)",
        "[https://endure.digital/es/lab/](https://endure.digital/es/lab/)",
        "[https://github.com/iendure/xml-sitemap-generator](https://github.com/iendure/xml-sitemap-generator)"
      ]
    },
    {
      "@type": "Person",
      "@id": "[https://eik.soy.cx/resume#person](https://eik.soy.cx/resume#person)",
      "name": "Fernando José Caicedo Albarello",
      "alternateName": "Fernando Caicedo",
      "url": "[https://eik.soy.cx/resume](https://eik.soy.cx/resume)",
      "jobTitle": "Senior Digital Architect · Knowledge Graphs Designer · Domain Investor",
      "sameAs": [
        "[https://github.com/iendure](https://github.com/iendure)",
        "[https://endure.digital/en/authors/fernando-caicedo/](https://endure.digital/en/authors/fernando-caicedo/)",
        "[https://www.youtube.com/@endure.digital/](https://www.youtube.com/@endure.digital/)",
        "[https://www.instagram.com/endure.digital/](https://www.instagram.com/endure.digital/)",
        "[https://x.com/endure_digital](https://x.com/endure_digital)"
      ]
    },
    {
      "@type": "Organization",
      "@id": "[https://endure.digital/#organization](https://endure.digital/#organization)",
      "name": "ENDURE",
      "alternateName": "ENDURE Colombia",
      "url": "[https://endure.digital](https://endure.digital)",
      "logo": "[https://raw.githubusercontent.com/iendure/iendure/refs/heads/main/logo.svg](https://raw.githubusercontent.com/iendure/iendure/refs/heads/main/logo.svg)",
      "slogan": "Built to last. From Colombia to the World.",
      "founder": { "@id": "[https://eik.soy.cx/resume#person](https://eik.soy.cx/resume#person)" },
      "sameAs": [
        "[https://github.com/iendure](https://github.com/iendure)",
        "[https://endure.digital/en/lab/](https://endure.digital/en/lab/)",
        "[https://endure.digital/es/lab/](https://endure.digital/es/lab/)",
        "[https://network.endure.digital/](https://network.endure.digital/)",
        "[https://sites.ego.cx/](https://sites.ego.cx/)",
        "[https://www.youtube.com/@endure.digital/](https://www.youtube.com/@endure.digital/)",
        "[https://www.instagram.com/endure.digital/](https://www.instagram.com/endure.digital/)",
        "[https://www.facebook.com/endure.digital/](https://www.facebook.com/endure.digital/)",
        "[https://x.com/endure_digital](https://x.com/endure_digital)"
      ]
    }
  ]
}
```

</details>