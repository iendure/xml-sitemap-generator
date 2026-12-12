#!/usr/bin/env python3
"""
Arch Linux TUI Sitemap Generator v1.1
- Validates runtime dependencies at startup; offers sudo install via pacman or yay.
- Interactive TUI prompts for start URL, output directory (created if missing), and concurrency.
- Excludes 404 and any error/non-OK responses (status >= 400 or request exceptions) from sitemaps.
- Outputs <host>-sitemap.xml when <= 5,000 valid URLs, or shards into <host>-sitemap-<n>.xml
  plus a <host>-sitemap.xml sitemap index when > 5,000 valid URLs.
"""

from __future__ import annotations

import asyncio
import os
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from collections import deque
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Deque, List, Optional, Set, Tuple
from urllib.parse import urljoin, urlparse, urlunparse
from xml.dom import minidom

MAX_URLS_PER_SITEMAP = 5000
SITEMAP_NS = "http://www.sitemaps.org/schemas/sitemap/0.9"

# (import_name, pacman_pkg, aur_pkg)
DEPENDENCIES: List[Tuple[str, Optional[str], Optional[str]]] = [
    ("rich", "python-rich", "python-rich"),
    ("httpx", "python-httpx", "python-httpx"),
    ("bs4", "python-beautifulsoup4", "python-beautifulsoup4"),
]

SKIP_EXTENSIONS = {
    ".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".ico", ".bmp",
    ".pdf", ".zip", ".tar", ".gz", ".rar", ".7z",
    ".mp3", ".mp4", ".avi", ".mov", ".wmv", ".webm", ".ogg",
    ".css", ".js", ".mjs", ".json", ".xml", ".rss", ".atom",
    ".woff", ".woff2", ".ttf", ".eot",
}


def check_and_install_dependencies() -> None:
    """Verify required Python packages and prompt for sudo installation on Arch Linux."""
    missing: List[Tuple[str, Optional[str], Optional[str]]] = []
    for mod_name, pac_pkg, aur_pkg in DEPENDENCIES:
        try:
            __import__(mod_name)
        except ImportError:
            missing.append((mod_name, pac_pkg, aur_pkg))

    if not missing:
        return

    print("[!] Missing required Python dependencies for xml-sitemap-generator_v1.1.py:")
    for mod_name, pac_pkg, aur_pkg in missing:
        print(f"    - {mod_name} (pacman: {pac_pkg or 'N/A'} | yay: {aur_pkg or 'N/A'})")

    has_yay = shutil.which("yay") is not None
    has_pacman = shutil.which("pacman") is not None

    if not has_pacman and not has_yay:
        print("[ERROR] Neither 'pacman' nor 'yay' was found. Install dependencies manually.")
        sys.exit(1)

    choice = input("\nInstall missing dependencies now using sudo? [Y/n]: ").strip().lower()
    if choice in ("n", "no"):
        print("[ERROR] Aborted due to missing dependencies.")
        sys.exit(1)

    pac_targets: List[str] = [pac_pkg for _, pac_pkg, _ in missing if pac_pkg]
    aur_targets: List[str] = [aur_pkg for _, pac_pkg, aur_pkg in missing if not pac_pkg and aur_pkg]

    try:
        if pac_targets and has_pacman:
            cmd = ["sudo", "pacman", "-S", "--needed", "--noconfirm", *pac_targets]
            print(f"[*] Running: {' '.join(cmd)}")
            subprocess.run(cmd, check=True)

        if aur_targets:
            if has_yay:
                cmd = ["yay", "-S", "--needed", "--noconfirm", *aur_targets]
                print(f"[*] Running: {' '.join(cmd)}")
                subprocess.run(cmd, check=True)
            else:
                print(f"[ERROR] AUR helper 'yay' not found for: {', '.join(aur_targets)}")
                sys.exit(1)
    except subprocess.CalledProcessError as exc:
        print(f"[ERROR] Package installation failed with exit code {exc.returncode}.")
        sys.exit(1)

    print("[+] Dependencies installed successfully. Continuing...\n")


check_and_install_dependencies()

import httpx  # noqa: E402
from bs4 import BeautifulSoup  # noqa: E402
from rich import box  # noqa: E402
from rich.console import Console  # noqa: E402
from rich.layout import Layout  # noqa: E402
from rich.live import Live  # noqa: E402
from rich.panel import Panel  # noqa: E402
from rich.prompt import IntPrompt, Prompt  # noqa: E402
from rich.table import Table  # noqa: E402
from rich.text import Text  # noqa: E402

console = Console()


@dataclass
class CrawlStats:
    host: str
    start_url: str
    output_dir: Path
    visited_count: int = 0
    queued_count: int = 0
    valid_count: int = 0
    skipped_404_count: int = 0
    skipped_error_count: int = 0
    active_workers: int = 0
    recent_valid_urls: List[str] = field(default_factory=list)


def normalize_url(raw_url: str, base_url: str, allowed_host: str) -> Optional[str]:
    """Resolve relative URLs, strip fragments, normalize scheme/host, and enforce same host."""
    cleaned = raw_url.strip()
    if not cleaned or cleaned.startswith(("mailto:", "tel:", "javascript:", "data:", "#")):
        return None

    joined = urljoin(base_url, cleaned)
    parsed = urlparse(joined)

    if parsed.scheme not in ("http", "https"):
        return None

    host = (parsed.hostname or "").lower()
    if not host or host != allowed_host.lower():
        return None

    path = parsed.path or "/"
    path = re.sub(r"/{2,}", "/", path)

    ext = os.path.splitext(path.lower())[1]
    if ext in SKIP_EXTENSIONS:
        return None

    return urlunparse((
        parsed.scheme.lower(),
        parsed.netloc.lower(),
        path,
        parsed.params,
        parsed.query,
        "",
    ))


def prettify_xml(elem: ET.Element) -> str:
    """Return formatted UTF-8 XML string."""
    rough = ET.tostring(elem, encoding="utf-8")
    reparsed = minidom.parseString(rough)
    return reparsed.toprettyxml(indent="  ", encoding="utf-8").decode("utf-8")


def write_urlset_file(filepath: Path, urls: List[str], lastmod: str) -> None:
    """Write a standard <urlset> sitemap XML file."""
    urlset = ET.Element("urlset", xmlns=SITEMAP_NS)
    for loc in urls:
        url_el = ET.SubElement(urlset, "url")
        loc_el = ET.SubElement(url_el, "loc")
        loc_el.text = loc
        lastmod_el = ET.SubElement(url_el, "lastmod")
        lastmod_el.text = lastmod

    filepath.write_text(prettify_xml(urlset), encoding="utf-8")


def write_sitemap_index_file(
    index_path: Path, shard_filenames: List[str], base_scheme: str, host: str, lastmod: str
) -> None:
    """Write a <sitemapindex> XML file referencing shard sitemaps."""
    sitemapindex = ET.Element("sitemapindex", xmlns=SITEMAP_NS)
    for fname in shard_filenames:
        sm_el = ET.SubElement(sitemapindex, "sitemap")
        loc_el = ET.SubElement(sm_el, "loc")
        loc_el.text = f"{base_scheme}://{host}/{fname}"
        lastmod_el = ET.SubElement(sm_el, "lastmod")
        lastmod_el.text = lastmod

    index_path.write_text(prettify_xml(sitemapindex), encoding="utf-8")


def generate_sitemaps(urls: List[str], output_dir: Path, host: str, scheme: str) -> List[Path]:
    """Generate <host>-sitemap.xml or shard automatically if valid URL count > 5,000."""
    output_dir.mkdir(parents=True, exist_ok=True)
    sorted_urls = sorted(set(urls))
    lastmod = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    generated_files: List[Path] = []

    base_filename = f"{host}-sitemap.xml"
    base_path = output_dir / base_filename

    if len(sorted_urls) <= MAX_URLS_PER_SITEMAP:
        write_urlset_file(base_path, sorted_urls, lastmod)
        generated_files.append(base_path)
    else:
        shards = [
            sorted_urls[i : i + MAX_URLS_PER_SITEMAP]
            for i in range(0, len(sorted_urls), MAX_URLS_PER_SITEMAP)
        ]
        shard_names: List[str] = []
        for idx, chunk in enumerate(shards, start=1):
            shard_name = f"{host}-sitemap-{idx}.xml"
            shard_path = output_dir / shard_name
            write_urlset_file(shard_path, chunk, lastmod)
            shard_names.append(shard_name)
            generated_files.append(shard_path)

        write_sitemap_index_file(base_path, shard_names, scheme, host, lastmod)
        generated_files.append(base_path)

    return generated_files


def build_dashboard(stats: CrawlStats) -> Panel:
    """Render live TUI status panel."""
    table = Table(box=box.SIMPLE, expand=True)
    table.add_column("Metric", style="bold cyan")
    table.add_column("Value", style="bold white", justify="right")

    table.add_row("Target Host", stats.host)
    table.add_row("Output Folder", str(stats.output_dir))
    table.add_row("Active Workers", str(stats.active_workers))
    table.add_row("Valid URLs (Included)", f"[green]{stats.valid_count}[/green]")
    table.add_row("Skipped 404s", f"[yellow]{stats.skipped_404_count}[/yellow]")
    table.add_row("Skipped Other Errors", f"[red]{stats.skipped_error_count}[/red]")
    table.add_row("Crawled / Checked", str(stats.visited_count))
    table.add_row("Queued URLs", str(stats.queued_count))

    shard_note = (
        f"[yellow]Sharding active (> {MAX_URLS_PER_SITEMAP} valid URLs)[/yellow]"
        if stats.valid_count > MAX_URLS_PER_SITEMAP
        else f"[green]Single sitemap mode (<= {MAX_URLS_PER_SITEMAP} valid URLs)[/green]"
    )

    recent_lines = "\n".join(f"  • {u}" for u in stats.recent_valid_urls[-8:]) or "  (waiting for valid URLs...)"
    body = Text.from_markup(
        f"{shard_note}\n\n[bold magenta]Recent Valid URLs:[/bold magenta]\n{recent_lines}"
    )

    layout = Layout()
    layout.split_column(
        Layout(table, name="metrics", size=12),
        Layout(Panel(body, border_style="dim"), name="feed"),
    )

    return Panel(
        layout,
        title="[bold green]ARCH LINUX TUI SITEMAP CRAWLER v1.1[/bold green]",
        subtitle="Omitting 404 & error URLs • Press Ctrl+C to stop and write valid URLs",
        border_style="bright_blue",
    )


async def crawl_site(start_url: str, output_dir: Path, concurrency: int = 12, max_pages: int = 25000) -> CrawlStats:
    """Asynchronously crawl same-host URLs and keep only HTTP < 400 (non-error) URLs."""
    parsed_start = urlparse(start_url)
    host = (parsed_start.hostname or "").lower()
    normalized_start = normalize_url(start_url, start_url, host) or start_url

    queue: Deque[str] = deque([normalized_start])
    queued_set: Set[str] = {normalized_start}
    seen_candidates: Set[str] = {normalized_start}
    visited_set: Set[str] = set()
    valid_urls: Set[str] = set()

    stats = CrawlStats(
        host=host,
        start_url=normalized_start,
        output_dir=output_dir,
        queued_count=len(queue),
    )

    semaphore = asyncio.Semaphore(concurrency)
    headers = {
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) ArchSitemapTUI/1.1 (+https://archlinux.org)"
    }

    async with httpx.AsyncClient(
        headers=headers,
        follow_redirects=True,
        timeout=httpx.Timeout(12.0, connect=6.0),
        verify=True,
    ) as client:

        async def worker(url: str) -> None:
            stats.active_workers += 1
            try:
                async with semaphore:
                    resp = await client.get(url)

                if resp.status_code == 404:
                    stats.skipped_404_count += 1
                    return

                if resp.status_code >= 400:
                    stats.skipped_error_count += 1
                    return

                final_norm = normalize_url(str(resp.url), str(resp.url), host) or url
                if final_norm not in valid_urls:
                    valid_urls.add(final_norm)
                    stats.valid_count = len(valid_urls)
                    stats.recent_valid_urls.append(final_norm)
                    if len(stats.recent_valid_urls) > 25:
                        stats.recent_valid_urls.pop(0)

                content_type = resp.headers.get("content-type", "").lower()
                if "text/html" in content_type:
                    soup = BeautifulSoup(resp.text, "html.parser")
                    for anchor in soup.find_all("a", href=True):
                        href = anchor.get("href")
                        if not href:
                            continue
                        norm = normalize_url(href, str(resp.url), host)
                        if norm and norm not in seen_candidates and len(seen_candidates) < max_pages:
                            seen_candidates.add(norm)
                            queue.append(norm)
                            queued_set.add(norm)
                            stats.queued_count = len(queue)
            except httpx.HTTPError:
                stats.skipped_error_count += 1
            except Exception:
                stats.skipped_error_count += 1
            finally:
                visited_set.add(url)
                stats.visited_count = len(visited_set)
                stats.queued_count = len(queue)
                stats.active_workers -= 1

        try:
            with Live(build_dashboard(stats), console=console, refresh_per_second=6) as live:
                tasks: Set[asyncio.Task] = set()
                while (queue or tasks) and len(visited_set) < max_pages:
                    while queue and len(tasks) < concurrency * 2 and len(visited_set) + len(tasks) < max_pages:
                        next_url = queue.popleft()
                        queued_set.discard(next_url)
                        stats.queued_count = len(queue)
                        task = asyncio.create_task(worker(next_url))
                        tasks.add(task)

                    if tasks:
                        done, tasks = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)
                        for d in done:
                            await d

                    live.update(build_dashboard(stats))

                if tasks:
                    await asyncio.gather(*tasks, return_exceptions=True)
                    live.update(build_dashboard(stats))
        except (KeyboardInterrupt, asyncio.CancelledError):
            console.print("\n[yellow][!] Crawl interrupted by user. Writing valid URLs collected so far...[/yellow]")

    stats.recent_valid_urls = sorted(valid_urls)
    return stats


def prompt_inputs() -> Tuple[str, Path, int]:
    """Collect target URL, destination directory, and concurrency via TUI."""
    console.print(
        Panel.fit(
            "[bold cyan]Sitemap Generator TUI v1.1[/bold cyan]\n"
            "Generates [bold]<host>-sitemap.xml[/bold], omits 404/error URLs, and shards above [bold]5,000[/bold] URLs.",
            border_style="cyan",
        )
    )

    while True:
        raw_url = Prompt.ask("[bold white]Enter target URL[/bold white] (e.g. https://indizi.endure.digital)").strip()
        if not re.match(r"^https?://", raw_url, flags=re.IGNORECASE):
            raw_url = f"https://{raw_url}"
        parsed = urlparse(raw_url)
        if parsed.hostname and "." in parsed.hostname:
            start_url = urlunparse((
                parsed.scheme.lower(),
                parsed.netloc.lower(),
                parsed.path or "/",
                parsed.params,
                parsed.query,
                "",
            ))
            break
        console.print("[red]Invalid URL. Please enter a valid domain or http(s) URL.[/red]")

    raw_dir = Prompt.ask(
        "[bold white]Enter output folder path[/bold white] (created automatically if missing)",
        default="./sitemaps",
    ).strip()
    output_dir = Path(os.path.expanduser(raw_dir)).resolve()

    concurrency = IntPrompt.ask("[bold white]Concurrent workers[/bold white]", default=12)
    concurrency = max(1, min(concurrency, 64))

    return start_url, output_dir, concurrency


def main() -> None:
    start_url, output_dir, concurrency = prompt_inputs()
    parsed = urlparse(start_url)
    host = (parsed.hostname or "site").lower()
    scheme = (parsed.scheme or "https").lower()

    stats = asyncio.run(crawl_site(start_url=start_url, output_dir=output_dir, concurrency=concurrency))
    valid_urls = stats.recent_valid_urls
    written_files = generate_sitemaps(urls=valid_urls, output_dir=output_dir, host=host, scheme=scheme)

    summary = Table(title="Sitemap Generation Complete (v1.1)", box=box.ROUNDED, border_style="green")
    summary.add_column("Generated File", style="bold white")
    summary.add_column("Size (bytes)", style="cyan", justify="right")

    for path in written_files:
        summary.add_row(str(path), str(path.stat().st_size))

    console.print()
    console.print(summary)
    console.print(f"[bold green]Valid URLs included:[/bold green] {len(valid_urls)}")
    console.print(f"[bold yellow]404s omitted:[/bold yellow] {stats.skipped_404_count}")
    console.print(f"[bold red]Other errors omitted:[/bold red] {stats.skipped_error_count}")


if __name__ == "__main__":
    main()
