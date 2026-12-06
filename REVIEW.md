# Review of Kwesi's checkout Playwright pull request

**Recommendation: Request changes; do not merge as release evidence.** The current suite has five material problems, ordered by risk.

1. **The happy path does not prove a successful order.** It waits a fixed five seconds and checks only that the body contains “Thank you”. It does not assert the order contents, order number, payment state or amount. It also clicks products by positional CSS selectors, making the test brittle. Replace sleeps with assertions on observable confirmation content and verify the complete expected order.
2. **The totals test starts with an empty cart.** A new browser page has no cart setup, yet the test expects £141.95. The expected value is not derived from the actions in the test and the assertion should fail or be meaningless. Add specific products, calculate the expected subtotal, discount and delivery from the specification, then assert the displayed total.
3. **The promo test is a false positive.** `expect(true).toBe(true)` passes even if applying the code does nothing or breaks the page. Assert the discount and final total, and add a check that only one code can be applied.
4. **The phone test is skipped rather than resolved.** A test skipped because it “fails on Fridays” is evidence of an unexplained environment dependency or defect, not a reason to remove coverage. Determine whether date, test data or application state causes the failure; make the test deterministic and keep it in the release suite.
5. **The configuration trades reliability and useful diagnostics for slow, noisy runs.** Five retries can conceal flaky failures; a 120-second timeout is excessive for this small local demo; headed mode and video on every run are costly defaults. Use headless CI, a small or zero retry count initially, targeted traces/video on failure, and explicit test isolation. `describe.serial` is unnecessary if tests have independent contexts.

## Merge blockers

- Tests must create their own known cart state and assert the actual business outcomes.
- Remove the unconditional promo assertion and investigate the skipped phone check.
- Do not describe tests against a live customer site as safe unless the target and test data are explicitly approved. The default `shop.kerbwise.example` is not the provided local demo target.

## Constructive guidance

Kwesi has made a useful first pass by identifying the main checkout journey and starting coverage. The next step is to make each test prove one requirement: arrange known data, perform user actions, and assert an observable outcome. Prefer role/label locators or stable test IDs over `nth-child`, and wait for state changes rather than elapsed time. Keep test data isolated and explain any skipped test with an owner and a removal condition.
