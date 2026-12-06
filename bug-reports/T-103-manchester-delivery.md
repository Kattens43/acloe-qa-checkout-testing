# T-103 — Delivery Fee Does Not Update When Delivery Region Changes

**Status:** Confirmed
**Severity:** Medium
**Urgency:** High
**Category:** Checkout / Delivery Pricing

## Environment

- Application: Fern & Thistle checkout demo
- Browser: Google Chrome
- Test scenario: Checkout with a promotional discount applied

## Description

When a customer applies the `WELCOME10` promo code and changes the delivery region from London to Manchester, the delivery fee remains at £20 instead of updating to Manchester's configured delivery fee of £15.

This causes the order summary to display an incorrect delivery charge.

## Preconditions

- The checkout page is open.
- Products worth £120 have been added to the cart.

## Steps to Reproduce

1. Open the checkout page.
2. Add products worth £120 to the cart.
3. Select