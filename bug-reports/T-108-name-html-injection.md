# T-108 — HTML injection through customer name field

**Status:** Confirmed  
**Severity:** High  
**Urgency:** High  
**Category:** Security / Input Handling

### Description
The checkout confirmation interprets HTML markup entered in the customer name field instead of displaying the input as plain text.

### Steps to reproduce
1. Open the checkout page.
2. Add a product to the cart.
3. Enter `<b>QA Test</b>` in the customer name field.
4. Complete the other required checkout fields.
5. Click Pay now.
6. Inspect the order confirmation.

### Expected result
The confirmation should display the customer input literally as `<b>QA Test</b>`, without interpreting it as HTML.

### Actual result
The confirmation displays QA Test in bold, showing that the HTML markup was interpreted.

### Evidence
The application rendered the supplied `<b>` element in the order confirmation.

### Recommendation
Escape or safely render all customer-supplied input as text. Avoid inserting untrusted input directly into `innerHTML`. Use safe DOM text APIs such as `textContent` where appropriate.

### Security note
This test confirms HTML injection. Further security assessment would be required to establish whether script execution is possible.