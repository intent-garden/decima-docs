#!/usr/bin/env python3
"""Build the three public Decima documentation languages and static laboratory."""
import argparse
from html.parser import HTMLParser
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
LANGUAGES = ('en', 'ru', 'zh')


def build(destination):
    if destination == ROOT or ROOT.is_relative_to(destination) or any(destination.is_relative_to(ROOT / p) for p in LANGUAGES):
        raise ValueError('Output must be outside documentation sources')
    destination.mkdir(parents=True, exist_ok=True)
    for language in LANGUAGES:
        subprocess.run([sys.executable, '-m', 'mkdocs', 'build', '--strict', '--clean',
                        '-f', str(ROOT / language / 'mkdocs.yml'), '--site-dir', str(destination / language)], check=True)
        for name in ['index.html', 'search/search_index.json', 'tools/ide/index.html', 'tools/d8_ide.exe']:
            artifact = destination / language / name
            if not artifact.is_file() or not artifact.stat().st_size:
                raise ValueError(f'Missing publication file: {language}/{name}')
    for name in ('index.html', 'llms.txt', 'ai-plugin.json', 'LICENSE'):
        shutil.copy2(ROOT / name, destination / name)
    shutil.copytree(ROOT / 'pattern-lab', destination / 'pattern-lab', dirs_exist_ok=True)
    for name in ['ru/pattern-lab/index.html', 'ru/pattern-lab-app/index.html', 'ru/pattern-lab-app/app.js']:
        if not (destination / name).is_file():
            raise ValueError('Pattern laboratory missing: ' + name)
    for name in ('index.html', 'a0/index.html', 'competition/index.html', 'two-tiles.a0'):
        if not (destination / 'ru' / 'rulerom' / name).is_file():
            raise ValueError('Missing RuleROM documentation: ' + name)
    (destination / 'CNAME').write_text('decima.rulerom.com\n')
    (destination / '.nojekyll').touch()
    (destination / 'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: https://decima.rulerom.com/sitemap.xml\n')
    sitemaps = ''.join(f'<sitemap><loc>https://decima.rulerom.com/{language}/sitemap.xml</loc></sitemap>' for language in LANGUAGES)
    (destination / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+sitemaps+'</sitemapindex>')
    if (destination / '.git').exists() or (destination / 'api').exists():
        raise ValueError('Private implementation must not be published')
    print('Built public Decima documentation: EN/RU/ZH, search, IDE downloads and pattern laboratory')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / '_site')
    build(parser.parse_args().output.resolve())
