# Moja kuharska knjiga

Osebna kuharska knjiga in meal prep planer: 2-tedenski plan malic in vikend obrokov, nakupovalni seznam z oceno stroškov v Spar Online, recepti s količinami po korakih in opomnik za naročilo.

- **Aplikacija:** `index.html` (statična stran, deluje na GitHub Pages)
- **Podatki:** `recipes.json` (recepti), `images.json` + `images/` (slike iz Magnifica), `prices.json` (cene Spar Online)
- **Izvorna koda:** `src/index.tpl.html` + `src/base.json` → `python3 src/build.py` zgradi `index.html`
- **Zgodovina sprememb:** [CHANGELOG.md](CHANGELOG.md)

Na GitHub Pages se plan, ocene in kljukice shranjujejo v brskalniku (localStorage) na posamezni napravi. Sinhronizacija med napravami deluje v Claude artefaktu.
