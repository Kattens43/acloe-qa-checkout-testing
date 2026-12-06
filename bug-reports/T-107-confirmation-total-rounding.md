# T-107 — Potential Order Total Rounding Discrepancy

**Status:** Unable to Reproduce
**Severity:** Medium
**Urgency:** Medium
**Category:** Checkout / Pricing
**Environment:** Fern & Thistle checkout demo, Chrome browser

## Description

A potential discrepancy was reported between the order total displayed during checkout and the total saved with the completed order.

An investigation was conducted using a Wool Scarf, London delivery, and the `WELCOME10` promotional code. The reported discrepancy could not be reproduced.

## Steps to Reproduce

1. Open the checkout page.
2. Add one Wool Scarf priced at £65.90.
3. Select London delivery (£20).
4. Apply the `WELCOME10` promotional code.
5. Complete checkout using valid customer details and a valid mobile number.
6. Compare the displayed checkout total with the saved order total.

## Expected Result

The displayed and saved order totals should match.

For this test scenario, the expected total was **£79.31**.

## Actual Result

No discrepancy was observed.

Both the displayed checkout total and the saved order total were £79.31.

## Evidence

The saved order total was inspected using the browser console:

```javascript
JSON.parse(localStorage.getItem('orderList')).at(-1).total
```

The returned value was:

`79.31`

This matched the displayed checkout total.

## Conclusion

The reported rounding discrepancy could not be reproduced using the tested product, delivery region, and promotional code combination.

Further testing with different product prices, promotional discounts, and delivery charges may be necessary to determine whether a rounding issue exists under other conditions.

## Recommendation

Use consistent monetary rounding when calculating, displaying, and storing order totals. Test additional combinations involving fractional values to identify any potential floating-point or rounding inconsistencies.