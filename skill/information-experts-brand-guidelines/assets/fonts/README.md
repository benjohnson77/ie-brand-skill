# Bundled fonts

These are the free fallback fonts for the brand's licensed typefaces:

- **Jost** → stands in for **AvantGarde Bk BT Demi** (headings). A geometric sans very close to
  ITC Avant Garde Gothic.
- **Montserrat** → stands in for **Avenir Heavy** (body/supporting text).

Both are licensed under the **SIL Open Font License 1.1**, which permits bundling and
redistribution. Weights included: Regular, Medium, SemiBold, Bold.

Having the actual TTFs here means branded documents render correctly even on a machine where the
fonts aren't installed (PDF embedding, LibreOffice conversion, matplotlib charts).

To make them available to the build tools in a session, run once:

```bash
python scripts/install_fonts.py     # copies these into ~/.fonts and refreshes the cache
```

If the client has licensed **AvantGarde** and **Avenir** and installed them, the helpers in
`ie_brand.py` detect and prefer them automatically — no change needed.
