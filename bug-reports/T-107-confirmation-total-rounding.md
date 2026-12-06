# T-107 — Incorrect order total due to rounding

**Status:** Unable to Reproduce  
**Severity:** Medium  
**Urgency:** Medium  
**Category:** Checkout / Pricing

### Steps to reproduce
1. Add one Wool scarf (£65.90).
2. Select London delivery (£20).
3. Apply WELCOME10.
4. Complete checkout using a valid mobile number.
5. Compare the displayed total with the saved order total.

### Expected result
The displayed and saved totals should match at £79.31.

### Actual result
Both totals were £79.31. No discrepancy was reproduced.

### Evidence
The saved order total was checked using:

JSON.parse(localStorage.getItem('orderList')).at(-1).total

The returned value was 79.31.

### Recommendation
Use consistent monetary rounding when calculating and storing order totals. Consider testing additional combinations that produce fractional floating-point values.