import httpx
from bs4 import BeautifulSoup


async def scrape_url(url: str) -> str:
    if not url or not url.strip():
        return ""
    try:
        async with httpx.AsyncClient(follow_redirects=True, timeout=15) as client:
            resp = await client.get(url, headers={"User-Agent": "Mozilla/5.0"})
            resp.raise_for_status()

        soup = BeautifulSoup(resp.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer", "header", "aside", "noscript"]):
            tag.decompose()

        text = soup.get_text(separator="\n", strip=True)
        # Collapse blank lines
        lines = [line for line in text.splitlines() if line.strip()]
        return "\n".join(lines)[:10000]
    except Exception:
        return ""
