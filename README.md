# API QA + DevTools-Style Checks Lab (synthetic, local)

Local QA lab over a synthetic in-process API and HTML/HAR-like fixtures:
API contract checks, status/header/latency assertions, console/network-style
log analysis, and static page checks of the kind you would eyeball in browser
DevTools (missing alt text, unlabelled inputs, heading order, broken assets).

## Honest scope
- Synthetic/local lab only. No real browser, Chrome DevTools session, or
  production site was automated or tested; the page/network inputs are
  hand-made fixtures and the checks are static analysis in Python.
- The API under test is an in-process fake, not a deployed service.

## Run
```bash
python3 -m unittest discover -s tests -v
python3 run_checks.py     # prints a QA report over the fixtures
```
See `TEST_PLAN.md` and `BUG_REPORT_EXAMPLE.md` (synthetic example).
