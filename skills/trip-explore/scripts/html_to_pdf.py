#!/usr/bin/env python3
"""Print the HTML dossier to PDF with headless Chromium, opening every proposal first.

Usage: python3 html_to_pdf.py index.html trip.pdf
Setup: pip install playwright && playwright install chromium
"""
import asyncio, sys, pathlib
from playwright.async_api import async_playwright

async def main(src, out):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page()
        await pg.goto(pathlib.Path(src).resolve().as_uri())
        # show all proposals, load lazy images, print in light mode
        await pg.evaluate("""() => {
          document.documentElement.dataset.theme = 'light';
          document.querySelectorAll('.variant').forEach(v => v.hidden = false);
          document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager');
          const h = document.getElementById('hint'); if (h) h.hidden = true;
        }""")
        await pg.wait_for_load_state('networkidle')
        await pg.wait_for_timeout(800)
        await pg.pdf(path=out, format='A4', print_background=True,
                     margin={'top': '12mm', 'bottom': '12mm', 'left': '10mm', 'right': '10mm'})
        await b.close()

asyncio.run(main(sys.argv[1], sys.argv[2]))
