# T-104 — International UK mobile number rejected

**Status:** Confirmed  
**Severity:** Medium  
**Urgency:** Medium  
**Category:** Checkout / Input Validation

### Description
The checkout rejects valid UK mobile numbers entered in international format using the +44 country code.

### Steps to reproduce
1. Open the checkout page.
2. Add a product to the cart.
3. Enter +447700900123 in the mobile number field.
4. Complete the other required checkout fields.
5. Click Pay now.

### Expected result
The checkout should accept valid UK mobile numbers in international format.

### Actual result
The checkout displays "Enter a valid phone number."

### Evidence
The phone validation expression only accepts numbers matching `^07\d{9}$`, excluding international-format numbers beginning with +44.

### Recommendation
Update phone validation to support valid UK mobile numbers in both national and international formats.