# Exercise Completion Note

## 1. Work Completed

- Reviewed the supplied QA brief, checkout specification, checkout page source code, eight customer support tickets and Kwesi's pull-request proposal.
- Prepared individual bug reports for all eight support tickets, distinguishing code-supported findings from issues requiring further browser or device verification.
- Created three Playwright release tests covering:
  1. Successful order completion and total calculation.
  2. Declined payment integrity.
  3. Enforcement of the one-promo-code-per-order rule.
- Prepared the README, pull-request review, test plan, release recommendation and decision log.
- Set up the local Python and Playwright testing environment on macOS.
- Installed the required dependencies and Chromium browser.
- Successfully collected all three Playwright tests using `pytest --collect-only -v`.
- Executed the complete test suite locally using `pytest -v`.

## 2. Local Test Execution Results

**Environment:**
- Operating system: macOS
- Python: 3.9.6
- Pytest: 8.4.2
- Playwright: 1.60.0
- Browser: Chromium

**Test results:**

| Test | Result | Observation |
|---|---|---|
| Complete order and confirmation | PASSED | The successful checkout scenario passed. |
| Declined payment integrity | FAILED | A simulated declined payment was recorded with status `paid`. |
| One promo code per order | FAILED | The application accepted a second promo code instead of rejecting it. |

### Test Execution Evidence

Two consecutive local executions produced consistent results:

- First execution: 1 passed, 2 failed (12.50 seconds).
- Second execution: 1 passed, 2 failed (11.47 seconds).

The second execution output was saved in `test-results.txt`.
The saved file was verified using `ls -lh` and `tail -n 8`.

Both failures consistently identified:
1. Declined payments incorrectly recorded as paid.
2. Acceptance of a second promo code.

**Overall result: 1 passed, 2 failed.**

Execution times: 12.50 seconds and 11.47 seconds across two consecutive executions.

The two automated test failures consistently expose defects in the supplied checkout implementation, rather than test-environment errors. Separate manual investigations also confirmed additional defects documented in the individual bug reports.

## 3. Omissions and Limitations

- Physical-device testing has not been performed. However, horizontal overflow was reproduced using browser mobile emulation at a 375 × 667 viewport. Testing on actual mobile devices and browsers remains outstanding.
- Large-text accessibility, slow-network conditions and real payment-provider integration have not been tested.
- T-107's rounding discrepancy was not reproduced in the tested scenario. The tested whole-number quantity produced matching displayed and stored totals. Additional valid price combinations should be investigated.
- The eight support-ticket reports have been prepared and their evidence statuses updated. Further testing may still be needed to verify the full impact of each issue.

## 4. Next Steps

- Confirm phone-format and promo-code requirements with Tom and Hannah.
- Investigate the full impact of the confirmed defects, particularly declined-payment handling, duplicate submissions and unsafe HTML insertion.
- Investigate additional rounding scenarios for T-107.
- Verify fixes using the existing Playwright regression tests.
- Perform additional mobile, accessibility and payment-provider testing before recommending a wider rollout.

## 5. AI Assistance Disclosure

I used ChatGPT to assist with structuring the test plan, drafting Playwright test code, reviewing the supplied requirements and preparing initial documentation.

I personally set up the local testing environment, installed the dependencies, collected the tests and executed the test suite on my Mac. I reviewed the resulting output and identified the two failing scenarios.

I reviewed the reports and test results to ensure that confirmed findings, unverified issues and testing limitations are clearly distinguished.

