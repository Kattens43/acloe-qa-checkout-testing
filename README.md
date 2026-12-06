# E-commerce Checkout Quality Assurance

**Manual Testing · Test Automation · Python · Playwright · Pytest**

A practical software quality assurance project focused on evaluating an e-commerce checkout application, investigating customer-reported defects, and building automated regression tests to assess release readiness.

Repository: https://github.com/Kattens43/acloe-qa-checkout-testing

## Project Overview

This project evaluates the checkout experience of the Fern & Thistle demo store. It combines exploratory testing, source-code investigation, defect reporting, test planning, pull-request review, and browser automation.

The objective was to identify risks that could affect customers, payment integrity, order accuracy, security, and the overall checkout experience.

## Key Results

| Area | Result |
|---|---|
| Support tickets investigated | 8 |
| Confirmed defects | 7 |
| Issues not reproduced | 1 |
| Automated release tests | 3 |
| Automated tests passed | 1 |
| Automated tests failed | 2 |

**Release assessment:** The supplied implementation was not ready for wider release. The two failing automated checks exposed defects in declined-payment handling and promo-code enforcement.

The results above reflect the recorded test execution; they are not a claim that the application has been fixed.

## Project Screenshots

### Desktop Checkout
![Desktop checkout](screenshots/checkout-desktop.png)

### Mobile Checkout — 375 × 667
![Mobile checkout](screenshots/checkout-mobile.png)

### Automated Test Results
![Pytest execution results](screenshots/pytest-results.png)

## Defects Investigated

| Ticket | Defect | Severity | Investigation result |
|---|---|---|---|
| T-101 | Rapid clicks can create duplicate orders | High | Confirmed |
| T-102 | Promo codes can be stacked | High | Confirmed |
| T-103 | Manchester delivery fee remains incorrect | Medium | Confirmed |
| T-104 | Valid international UK mobile format rejected | Medium | Confirmed |
| T-105 | Declined payment recorded as paid | Critical | Confirmed |
| T-106 | Horizontal overflow on mobile viewport | Low | Confirmed |
| T-107 | Possible confirmation total rounding discrepancy | Medium | Not reproduced |
| T-108 | HTML injection through customer name | High | Confirmed |

Individual reports, reproduction steps, evidence, and recommendations are available in [`bug-reports/`](bug-reports/).

## Automated Testing

Three browser-based regression tests were developed using Python, Playwright, and Pytest.

| Test | Expected behaviour | Recorded result |
|---|---|---|
| Successful checkout | Correct order total and confirmation | PASS |
| Declined payment | Declined payment must not create a paid order | FAIL |
| Promo-code restriction | Only one promo code may be applied | FAIL |

The failed tests are intentional defect evidence. They should remain failing until the application is corrected and the tests pass against the fixed implementation.

### Test execution

```bash
pytest -v
```

Saved execution output: [`test-results.txt`](test-results.txt)

## Technical Skills Demonstrated


- **Python:** Writing structured automated tests using functions, modules, classes, and standard-library utilities.
- **Playwright:** Browser automation using the synchronous API, Chromium, page navigation, form interaction, and browser contexts.
- **Locators:** Using accessible role-based locators, CSS selectors, and element selection with `.nth()`.
- **Assertions:** Validating page content, order totals, confirmation messages, payment status, and error notifications using Playwright's `expect()` API.
- **Pytest:** Organising test cases, using reusable fixtures, session-scoped setup, test discovery, and automated execution.
- **Test Environment Management:** Running a local HTTP server, configuring browser execution, and managing browser setup and teardown.
- **Browser Storage Validation:** Inspecting `localStorage` to verify saved orders and payment integrity.
- **Exploratory Testing:** Investigating customer-reported issues, reproducing defects, and verifying application behaviour.
- **Defect Reporting:** Documenting reproducible steps, expected and actual results, severity, urgency, evidence, and recommendations.
- **Regression Testing:** Automating successful checkout, declined payment, and promotional-code validation scenarios.
- **Git and GitHub:** Managing source control, commits, repository updates, and publishing QA portfolio work.

## Project Structure

```text
acloe-qa-checkout-testing/
├── bug-reports/
│   ├── T-101-duplicate-orders.md
│   ├── T-102-promo-stacking.md
│   ├── T-103-manchester-delivery.md
│   ├── T-104-international-mobile-format.md
│   ├── T-105-declined-payment-marked-paid.md
│   ├── T-106-mobile-horizontal-overflow.md
│   ├── T-107-confirmation-total-rounding.md
│   └── T-108-name-html-injection.md
├── tests/
│   └── test_checkout_release.py
├── README.md
├── TEST-PLAN.md
├── REVIEW.md
├── REPLY.md
├── DECISIONS.md
├── FORM-NOTE.md
└── test-results.txt
```

## Run Locally

### Requirements

- Python 3.9 or newer
- Chromium
- Dependencies listed in `requirements.txt`

### Installation

```bash
git clone https://github.com/Kattens43/acloe-qa-checkout-testing.git

cd acloe-qa-checkout-testing

python3 -m venv venv

source venv/bin/activate

python -m pip install --upgrade pip

pip install -r requirements.txt

playwright install chromium
```

### Run the automated tests

```bash
pytest -v
```

The supplied checkout demo can also be opened locally:

```bash
python -m http.server 8000
```

Visit `http://127.0.0.1:8000/shop-demo.html`.

Use test data only. The demo simulates payment and does not perform real payment processing.

## Additional QA Documentation

- [`TEST-PLAN.md`](TEST-PLAN.md) — Testing scope, priorities, entry and exit criteria.
- [`REVIEW.md`](REVIEW.md) — Review of the proposed Playwright pull request.
- [`REPLY.md`](REPLY.md) — QA release recommendation and customer communication.
- [`DECISIONS.md`](DECISIONS.md) — Testing assumptions, limitations, and decisions.
- [`FORM-NOTE.md`](FORM-NOTE.md) — Exercise completion note and AI assistance disclosure.

## Limitations

This project uses a local demonstration application and simulated payment behaviour. It does not validate real payment-provider integration, production database concurrency, backend API security, or actual customer transactions.

Mobile overflow was reproduced using browser emulation at a 375 × 667 viewport. Physical-device testing remains outstanding. The rounding discrepancy in T-107 was not reproduced in the tested scenario.

## Author

**QA Engineering Portfolio Project**

GitHub: [@Kattens43](https://github.com/Kattens43)

Repository: [acloe-qa-checkout-testing](https://github.com/Kattens43/acloe-qa-checkout-testing)
