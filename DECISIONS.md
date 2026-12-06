# QA decisions, assumptions and open questions

## Decisions and assumptions
- Treat `checkout-spec.md` version 3 as the source of expected behaviour because the brief identifies it as the checkout rules.
- Treat the payment flow as simulated only. Findings about `localStorage` and the phone-suffix decline trigger are not evidence of actual bank charges.
- Distinguish code-confirmed defects from customer-reported symptoms that need browser/device reproduction. Do not claim a ticket was reproduced where the supplied materials do not prove it.
- Use critical/high severity for payment status, duplicate orders, price integrity and injection risks. Urgency reflects how soon the business should act; it is not interchangeable with severity.
- The three release tests are deliberately regression-oriented and assert user-visible outcomes, not implementation details where avoidable.
- The checkout's supported international phone formats are unspecified. The `+44` example should be accepted or explicitly disallowed by a product decision, not silently assumed.
- T-108 confirms unsafe HTML interpretation of customer-controlled input. JavaScript execution and the full extent of any cross-site scripting vulnerability have not been established.

## Not covered / reasons
- Real card authorisation, settlement, refunds and bank authentication cannot be tested with this local browser-only demo.
- Production database concurrency, API validation and server-side idempotency cannot be assessed because no backend is supplied.
- The narrow-screen horizontal overflow was reproduced using browser mobile emulation at a 375 × 667 viewport. Physical-device testing remains outstanding, so behaviour across actual mobile devices and browsers has not yet been verified.
- T-107's rounding discrepancy was not reproduced in the tested scenario. The tested whole-number quantity produced matching displayed and stored totals. Additional valid price combinations should be investigated.

## Questions

### For Hannah
- Is Friday's advertising date fixed, or can rollout be delayed until critical/high risks are resolved?
- Who owns customer communication and reconciliation for orders placed during the pilot?
- What is the acceptable release threshold for unresolved medium-severity issues?

### For Tom
- What are the intended supported UK mobile formats (national `07…`, international `+447…`, or both)?
- Is the real payment integration expected to use an idempotency key and authoritative provider status before creating a paid order?
- Should promo code entry reject every second application, including reapplying the same code?
- Can you confirm whether the one-penny report occurs with valid whole-number quantities, and provide the customer's cart and region if available?

### For Dele
- Can support provide the affected cart, region, promo sequence and device/browser for T-102, T-103, T-106 and T-107?
- Can affected pilot orders be matched to actual provider outcomes before customer updates are sent?

## Additional investigation — Empty cart

- Empty-cart validation was tested directly with no products in the cart. The checkout displayed "Your cart is empty." and did not create an order.
- The empty cart shown after a successful checkout is expected because the application clears the cart after saving the order.
- No additional defect was raised.
