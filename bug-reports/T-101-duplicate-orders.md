# T-101 — Duplicate orders created by rapid Pay clicks

**Status:** Confirmed  
**Severity:** High  
**Urgency:** High  
**Category:** Checkout / Payment

### Description
Clicking the Pay button twice rapidly creates two separate order records with the same order number. This creates a risk of duplicate orders and potential duplicate charges.

### Steps to reproduce
1. Open the checkout page.
2. Add products worth at least £50 to the cart.
3. Enter a valid customer name and UK mobile number.
4. Open Chrome Developer Tools.
5. Execute two rapid clicks on the Pay button:
   `document.querySelector('#pay').click();`
   `document.querySelector('#pay').click();`
6. Inspect `localStorage.getItem('orderList')`.

### Expected result
Only one order should be created for one checkout attempt. The Pay button should prevent repeated submissions while processing.

### Actual result
Two separate order records were created with the same order number (1001), each showing a total of £85.90 and a paid status.

### Evidence
- Two order records were present in `orderList`.
- Both records had order number 1001.
- The orders counter returned 2.
- The defect was reproduced using two rapid clicks.

### Recommendation
Prevent repeated submissions while payment is processing. Generate and persist unique order identifiers safely, and only mark an order as paid after successful bank confirmation.