# T-102 — Repeated Promo-Code Applications Increase the Discount

**Status:** Confirmed
**Severity:** High
**Urgency:** High
**Category:** Promotions / Pricing
**Environment:** Fern & Thistle local demo application, Chrome browser

## Description

The checkout allows the `WELCOME10` promotional code to be applied repeatedly to the same order. Each application deducts another 10% from the remaining subtotal, allowing the customer to receive a discount greater than the intended 10%.

## Preconditions

- The checkout application is running.
- The cart contains products with a subtotal of £120.00.
- The promotional code `WELCOME10` is available.

## Steps to Reproduce

1. Open the checkout page.
2. Add products until the subtotal is £120.00.
3. Enter `WELCOME10` in the promo-code field.
4. Click **Apply**.
5. Repeat the application twice more.
6. Observe the displayed discount and final order total.

## Expected Result

The promotional code should apply only once per order.

Expected calculation:

- Subtotal: £120.00
- Discount (10%): £12.00
- Delivery: £20.00
- Expected total: £128.00

Further attempts to apply the same code should be rejected or ignored.

## Actual Result

The checkout accepted three applications of the same promotional code.

Displayed calculation:

- Subtotal: £120.00
- First discount: £12.00
- Second discount: £10.80
- Third discount: £9.72
- Total discount: £32.52
- Delivery: £20.00
- Final total: £107.48

The customer received a cumulative discount of 27.1% instead of the intended 10%.

## Evidence

Three successive applications of `WELCOME10` produced:

| Application | Additional discount |
|---|---:|
| First | £12.00 |
| Second | £10.80 |
| Third | £9.72 |
| **Total** | **£32.52** |

The checkout recalculated each discount against the remaining subtotal.

## Business Impact

- Customers can receive unauthorised discounts.
- The business may lose revenue on affected orders.
- Promotional campaign budgets and pricing controls may be undermined.
- Repeated application creates inconsistent checkout pricing.

## Recommendation

Enforce the one-promotion-per-order rule.

Track whether a promotional code has already been applied and prevent duplicate applications. Validate promotional eligibility before recalculating the order total, and ensure pricing rules are enforced by the backend in a production implementation.