# T-108 — HTML Injection Through Customer Name Field

**Status:** Confirmed
**Severity:** High
**Urgency:** High
**Category:** Security / Input Handling
**Environment:** Fern & Thistle checkout demo, Chrome browser

## Description

The checkout confirmation interprets HTML markup entered into the customer name field instead of displaying the supplied input as plain text.

This indicates that customer-supplied data is being rendered as HTML without appropriate escaping or sanitisation.

## Preconditions

- The checkout page is open.
- At least one product has been added to the cart.

## Steps to Reproduce

1. Open the checkout page.
2. Add a product to the cart.
3. Enter the following value in the customer name field:

   `<b>QA Test</b>`

4. Complete the other required checkout fields.
5. Click **Pay now**.
6. Inspect the order confirmation.

## Expected Result

The confirmation should display the customer input literally as:

`<b>QA Test</b>`

The browser should not interpret the supplied markup as an HTML element.

## Actual Result

The confirmation displays **QA Test** in bold.

The supplied HTML markup is interpreted and rendered by the browser rather than displayed as plain text.

## Evidence

The application rendered the customer-supplied `<b>` element in the order confirmation, confirming that HTML injection is possible through the customer name field.

## Business and Security Impact

Untrusted customer input being interpreted as HTML creates a potential security risk. Depending on how the application handles other HTML elements and attributes, this behaviour could expose users to further injection vulnerabilities.

It may also allow misleading content to appear in order confirmations.

## Recommendation

- Escape or safely render all customer-supplied input as text.
- Avoid inserting untrusted input directly into `innerHTML`.
- Use safe DOM APIs such as `textContent` when displaying customer-provided text.
- Review other areas where customer-supplied data is rendered.

## Security Note

This test confirms HTML injection through the customer name field. JavaScript execution and full cross-site scripting (XSS) have not been established and would require separate, controlled security testing.