# Fern & Thistle checkout QA exercise

This repository contains the supplied checkout demo and specification, eight support-ticket investigations, a review of Kwesi's proposed Playwright tests, a release recommendation, and three Python Playwright regression checks.

## Requirements
- Python 3.9 or newer
- Chromium
- Python packages in `requirements.txt`

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
playwright install chromium
```

The tests use Playwright's managed Chromium installation by default. Install it with `playwright install chromium`.

If you want to use a different Chromium executable, set the `CHROMIUM_PATH` environment variable before running pytest.

## Run the tests

```bash
pytest
```

The three tests cover:
1. A complete £115 basket with `WELCOME10` and London delivery, expecting £123.50 and a matching confirmation.
2. A simulated declined payment, which must not create a paid order.
3. Enforcement of the one-promo-code-per-order rule.

The second and third checks are expected to fail against the supplied release-candidate implementation because they expose defects described in the bug reports. A failing regression test is useful evidence of a defect; it is not a passing release gate. The test runner needs a working local Chromium installation.

## Manual test target

The demo can be served from this directory with `python -m http.server 8000`, then opened at `http://127.0.0.1:8000/shop-demo.html`. Do not use real customer or payment data.

## Contents
- `bug-reports/` — one report per support ticket, including evidence status
- `tests/test_checkout_release.py` — three release checks
- `REVIEW.md` — pull-request review
- `REPLY.md` — recommendation to Hannah (under 120 words)
- `TEST-PLAN.md` — release test plan
- `DECISIONS.md` — assumptions, exclusions and open questions
- `FORM-NOTE.md` — exercise completion note and AI disclosure
- `test-results.txt` — saved output from the test execution