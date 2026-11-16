# DECIMA-8 public documentation

The public documentation at **https://decima.rulerom.com/**, extracted from the
website subtree of Decima-8-Sanctum. This clean repository contains website sources,
images, the static pattern laboratory and existing public IDE downloads. It does
not contain the private runtime/research repository or its Git history.

## Build and preview

Python 3.10 or newer:

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python tools/build.py
python3 -m http.server 8080 --directory _site
```

All three languages build strictly. Open `/en/`, `/ru/` or `/zh/`.
The root selects the browser language and has explicit links without JavaScript.

- `en/`, `ru/`, `zh/`: MkDocs sources and templates.
- `/ru/pattern-lab/`: the static pattern laboratory; `/pattern-lab/` redirects here.
- `https://ide.decima8.org/`: the separate D8Type application service. The Pages
  migration does not move that backend.
- Existing `tools/d8_ide.exe` downloads remain available in all three languages.
- Historical Tier 5 pages are existing explanatory stubs, not private RTL sources.

## Publishing and maintenance

Edit the documentation in this repository and push to `main`. GitHub Actions
builds and publishes a complete GitHub Pages artifact; pull requests build without
deploying. Manual workflow dispatch is available. No S3 keys are needed.

Set CNAME `decima` in the `rulerom.com` DNS zone to `intent-garden.github.io`.
Custom domain: `decima.rulerom.com`. Enable Enforce HTTPS once the certificate is ready.
The `decima8.org` landing page is a separate website and is unaffected.

The initial documentation snapshot came from `sites/decima` in Sanctum, revision
`28e0fcac07b0cec34251324d7826108e4f23403a`. Further documentation changes belong
here; importing updates from the old subtree requires review of the website files
only. Preserve the supplied LICENSE when redistributing the original material.
