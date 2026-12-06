# T-104 — International UK Mobile Number Rejected

**Status:** Confirmed
**Severity:** Medium
**Urgency:** Medium
**Category:** Checkout / Input Validation
**Environment:** Fern & Thistle checkout demo, Chrome browser

## Description

The checkout form rejects valid UK mobile numbers entered in international format using the `+44` country code.

Although the number is a valid international-format representation of a UK mobile number, the checkout validation only accepts numbers beginning with `07`.

## Preconditions

- The checkout page is open.
- At least one product has been added to the cart.

## Steps to Reproduce

1. Open the checkout page.
2. Add a product to the cart.
3. Enter `+447700900123` in the mobile number field.
4. Complete the other required checkout fields.
5. Click **Pay now**.
6. Observe the phone number validation message.

## Expected Result

The checkout should accept valid UK mobile numbers in both national and international formats, including numbers beginning with `+44`.

## Actual Result

The checkout rejects the international-format number and displays:

`Enter a valid phone number.`

## Evidence

The phone validation expression in the checkout source code is:

`^07\d{9}$`

This expression only accepts numbers beginning with `07`, followed by nine digits. It does not support the international `+44` format.

## Business Impact

Customers entering their mobile numbers in international format may be unable to complete checkout. This creates unnecessary friction and may prevent legitimate customers from placing orders.

## Recommendation

Update phone number validation to support valid UK mobile numbers in both national and international formats. Consider normalising accepted numbers before storing or processing them.