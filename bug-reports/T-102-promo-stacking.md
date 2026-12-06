# T-102 — Repeated WELCOME10 applications increase discount

**Status:** Confirmed  
**Severity:** High  
**Urgency:** High  
**Category:** Promotions / Pricing

### Description
The checkout allows customers to apply the WELCOME10 promo code repeatedly. Each application deducts another 10% from the remaining subtotal, resulting in a discount greater than the specified 10%.

### Steps to reproduce
1. Open the checkout page.
2. Add products with a subtotal of £120.
3. Enter WELCOME10 in the promo-code field.
4. Click Apply three times.
5. Observe the discount and final total.

### Expected result
WELCOME10 should apply a single 10% discount of £12.00. Further applications should be rejected or ignored.

Expected total, including £20 delivery: £128.00.

### Actual result
After three applications, the checkout displayed:
- Subtotal: £120.00
- Discount: £32.52
- Delivery: £20.00
- Total: £107.48

### Evidence
Three applications produced discounts of £12.00, £10.80 and £9.72, totalling £32.52.

### Recommendation
Enforce the one-code-per-order rule. Prevent duplicate applications and validate promo-code usage before recalculating the order total.