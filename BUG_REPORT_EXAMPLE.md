# Bug report example (synthetic, from BAD_HTML fixture)
Title: Product image has no alt text; search input has no label
Severity: Medium (accessibility) | Environment: local fixture, static check
Steps: run `python3 run_checks.py`; inspect "Bad page issues".
Expected: every img has alt; every input has an associated label.
Actual: `img missing alt: a.png`, `input missing label: q`.
Evidence: checker output in run_checks.py. Regression test:
`test_bad_page_flags_known_issues` in tests/test_qa_lab.py.
