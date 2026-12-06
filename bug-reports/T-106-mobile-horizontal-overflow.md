# T-106 — Mobile layout horizontal overflow

**Status:** Confirmed
**Severity:** Low  
**Urgency:** Low  
**Category:** UI / Responsive Design

### Steps to reproduce
1. Open the checkout page.
2. Enable mobile device emulation in Chrome DevTools.
3. Set the viewport to 375 × 667.
4. Inspect the checkout page and attempt horizontal scrolling.

### Expected result
The checkout page should fit within the mobile viewport without horizontal overflow.

### Actual result
The product items were arranged vertically, the order summary did not fit within the page, and horizontal scrolling occurred.

### Evidence
The checkout content extended beyond the mobile viewport, requiring horizontal scrolling.

### Conclusion
The reported mobile layout issue could be reproduced at the tested viewport size.

### Recommendation
Review the responsive layout and ensure the product cards and order summary fit within smaller screen widths.