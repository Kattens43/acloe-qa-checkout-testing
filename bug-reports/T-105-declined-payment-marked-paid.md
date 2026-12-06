# T-105 — Declined payment is recorded as paid

**Status:** Confirmed
**Severity:** Critical
**Urgency:** Immediate

## Steps to reproduce
1. Add products totalling at least £50.
2. Enter a name and a valid mobile number ending in `0` (the demo's decline trigger).
3. Click **Pay now**.
4. Observe the confirmation immediately and the toast after about 1.2 seconds.

### Expected result
A declined payment must not create a paid order or show a paid confirmation. The customer should receive a clear decline message and a safe retry path.

### Actual result
The order is stored with `status: 'paid'` and the confirmation says paid before the delayed callback checks the phone suffix and displays the decline message.

### Evidence
Browser testing with a phone number ending in 0 produced the message "Payment declined. Please try again."

However, the order was still saved in localStorage with status: "paid".

The order record contained order number 1001 and a total of GBP 110.00.

### Recommendation
Do not create or mark an order as paid until successful payment confirmation is received. Handle declined payments without recording them as paid orders.

