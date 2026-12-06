# Checkout test plan — Fern & Thistle

## Objective
Decide whether the checkout is safe and usable enough to expand beyond the 50-customer pilot, then establish a small automated release gate.

## Test order and rationale
1. **Payment and order integrity (highest priority):** successful, declined, repeated and interrupted submissions; verify an order is marked paid only after bank confirmation and that one submission creates one unique order.
2. **Price integrity:** product prices, quantity, stock limits, minimum basket, delivery by region, free-delivery threshold, one promo code, discount calculation and consistent penny rounding. Compare summary, payment amount and confirmation.
3. **Customer details and security:** required name, supported UK mobile formats, malformed input, HTML/script-like names, keyboard use and accessible error messages.
4. **Responsive and resilience:** narrow viewports, large text, keyboard focus, slow network, reload/back behaviour and cart persistence.
5. **Regression automation:** three release checks cover a complete priced order, declined-payment handling, and the one-promo-code rule. Add focused tests as fixes land.

## Entry criteria
Use the supplied local `shop-demo.html` and version 3 checkout specification. Confirm the test environment is isolated and that no real payment or customer data is involved.

## Exit criteria
No open critical or high-severity payment, order-integrity, pricing, security or checkout-blocking defects; all three release checks pass; manual mobile and large-text checks are complete; known limitations are accepted by Hannah.

## Exclusions
This exercise cannot validate real card processing, bank authentication, courier integration, production order persistence, server-side security controls, production monitoring or actual customer account/order reconciliation. The provided page stores data in browser localStorage and simulates payment.

## Additional time / real-device coverage
With more time, test on representative older iOS and Android phones, small screens and large-text/accessibility settings; throttle to slow data; test browser refresh, multiple tabs and interrupted requests; validate screen readers and keyboard-only operation; and exercise real payment-provider sandbox outcomes including pending, declined, approved and timeout states. Confirm server-side validation, idempotency and audit logs with Tom.
