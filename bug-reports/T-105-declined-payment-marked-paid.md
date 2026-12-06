# T-105 — Declined Payment Incorrectly Recorded as Paid

**Status:** Confirmed
**Severity:** Critical
**Urgency:** Immediate
**Component:** Checkout / Payment Processing
**Environment:** Fern & Thistle local demo application, Chrome browser

## Description

When a customer attempts to pay using a mobile number ending in `0` (the demo's payment-decline trigger), the application records the order as paid before the simulated payment response is evaluated.

This results in conflicting payment information: the customer receives a payment-declined message, while the order is stored with a paid status.

## Preconditions

- The checkout application is running.
- The cart contains products totalling at least £50.
- A valid customer name and mobile number are available.

## Steps to Reproduce

1. Open the checkout application.
2. Add products to the cart with a total of at least £50.
3. Enter a customer name.
4. Enter a valid mobile number ending in `0`.
5. Click **Pay now**.
6. Observe the checkout confirmation and subsequent payment message.
7. Inspect the saved order in browser localStorage.

## Expected Result

- The application should wait for the payment result before marking an order as paid.
- A declined payment must not create a paid order.
- The customer should receive a clear decline message and a safe retry option.

## Actual Result

- The order is saved immediately with `status: 'paid'`.
- The confirmation initially indicates successful payment.
- Approximately 1.2 seconds later, the application displays: "Payment declined. Please try again."
- The saved order remains marked as paid despite the declined payment.

## Evidence

Browser testing using a mobile number ending in `0` reproduced the issue.

The saved localStorage order contained:

- Order number: `1001`
- Total: `£110.00`
- Status: `paid`

The browser displayed the payment-declined message even though the saved order retained its paid status.

## Business Impact

- Orders may be incorrectly represented as successfully paid.
- Customers and support staff may receive contradictory payment information.
- Order fulfilment and financial reconciliation may be affected.
- The defect creates a significant risk to payment integrity and customer trust.

## Recommendation

Separate order creation from payment confirmation. Only transition an order to a paid state after receiving a successful payment result.

For declined payments, retain an appropriate failed or pending state, display a clear message, and provide a safe retry mechanism. Avoid creating duplicate orders during retries.