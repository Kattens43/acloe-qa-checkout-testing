# T-103 — Delivery fee remains unchanged after changing region

**Status:** Confirmed  
**Severity:** Medium  
**Urgency:** High  
**Category:** Checkout / Delivery Pricing

### Description
When a customer applies a promo code and changes the delivery region from London to Manchester, the delivery fee remains at £20 instead of updating to Manchester's configured fee of £15.

### Steps to reproduce
1. Open the checkout page.
2. Add products worth £120.
3. Select London as the delivery region.
4. Apply the WELCOME10 promo code.
5. Change the delivery region to Manchester.
6. Observe the delivery fee in the order summary.

### Expected result
The delivery fee should update from £20 to £15 when Manchester is selected.

### Actual result
The delivery fee remains at £20 after changing the region to Manchester.

### Evidence
The source code defines Manchester delivery as £15. The checkout retained the London fee of £20 after the region was changed with a promo code applied.

### Recommendation
Recalculate the delivery fee whenever the delivery region changes, regardless of whether a promo code has been applied.