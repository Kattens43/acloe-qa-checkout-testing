# T-101 — Duplicate Orders Created by Rapid Pay Clicks

**Status:** Confirmed
**Severity:** High
**Urgency:** High
**Category:** Checkout / Payment
**Environment:** Fern & Thistle local demo application, Chrome browser

## Description

Rapidly clicking the Pay button twice creates two separate order records for a single checkout attempt. Both records can have the same order number, resulting in duplicate order entries and a risk of duplicate fulfilment or payment processing.

## Preconditions

- The checkout application is running.
- The cart contains products worth at least £50.
- A valid customer name and UK mobile number are available.

## Steps to Reproduce

1. Open the checkout page.
2. Add products worth at least £50 to the cart.
3. Enter a valid customer name and UK mobile number.
4. Open Chrome Developer Tools and navigate to the Console.
5. Execute the following commands in quick succession:

   ```javascript
   document.querySelector('#pay').click();
   document.querySelector('#pay').click();
   ```

6. Inspect the saved order records:

   ```javascript
   JSON.parse(localStorage.getItem('orderList'));
   ```

7. Compare the number of records and their order identifiers.

## Expected Result

- Only one order should be created for a single checkout attempt.
- The Pay button should prevent repeated submissions while the first request is processing.
- Each successfully created order should have a unique identifier.

## Actual Result

Two separate order records were created following two rapid clicks.

Both records contained:
- Order number: `1001`
- Order total: `£85.90`
- Payment status: `paid`

The order list contained two records for the same checkout attempt.

## Evidence

- Reproduced using two rapid JavaScript-triggered clicks on the Pay button.
- Two separate records were found in `localStorage` under `orderList`.
- Both records had the same order number (`1001`).
- The order count returned `2`.

## Business Impact

- Customers may receive duplicate order records for one purchase attempt.
- Duplicate orders could lead to repeated fulfilment.
- If connected to a real payment provider without appropriate safeguards, repeated submissions could create duplicate payment requests.
- Order tracking and financial reconciliation may become unreliable.

## Recommendation

Implement duplicate-submission protection by disabling the Pay button while checkout processing is in progress.

Add server-side idempotency protection in a production implementation so repeated requests for the same checkout attempt cannot create multiple orders.

Generate unique order identifiers and ensure that an order is only marked as paid after successful payment confirmation.

**Note:** This investigation confirmed duplicate records in the demo's localStorage. It did not establish that real bank charges occurred.