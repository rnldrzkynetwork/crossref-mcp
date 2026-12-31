import os
from mcp.server.fastmcp import FastMCP
import httpx

mcp = FastMCP("crossref", host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))
EMAIL = "rnldrzkynetwork@gmail.com"

@mcp.tool()
def cari_crossref(kata_kunci: str, jumlah: int = 5) -> list[dict]:
    """Cari artikel dan jurnal di Crossref."""
    r = httpx.get(
        "https://api.crossref.org/works",
        params={"query": kata_kunci, "rows": jumlah, "mailto": EMAIL},
        timeout=30,
    )
    r.raise_for_status()
    hasil = []
    for it in r.json()["message"]["items"]:
        tahun = (it.get("issued") or {}).get("date-parts", [[None]])[0][0]
        hasil.append({
            "judul": (it.get("title") or [""])[0],
            "tahun": tahun,
            "doi": it.get("DOI"),
            "jurnal": (it.get("container-title") or [""])[0],
        })
    return hasil

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
