# T-106 — Mobile Layout Horizontal Overflow

**Status:** Not Reproduced on Retest
**Severity:** Low
**Urgency:** Low
**Category:** UI / Responsive Design
**Environment:** Fern & Thistle checkout demo, Chrome DevTools mobile emulation

## Description

A horizontal overflow issue was initially reported when viewing the checkout page at a mobile viewport size of 375 × 667 pixels.

During the initial investigation, some checkout content appeared to extend beyond the viewport, requiring horizontal scrolling. However, the issue was not reproduced during a subsequent retest after refreshing the page.

## Initial Steps to Reproduce

1. Open the checkout page.
2. Enable mobile device emulation in Chrome DevTools.
3. Set the viewport to 375 × 667 pixels.
4. Inspect the checkout page and attempt horizontal scrolling.

## Expected Result

The checkout page should fit within the mobile viewport without requiring horizontal scrolling.

## Initial Actual Result

During the initial investigation, the checkout content appeared to extend beyond the mobile viewport, and horizontal scrolling was observed.

## Retest Result

After refreshing the checkout page and repeating the test at 375 × 667 pixels, horizontal overflow was not observed.

The issue could not be consistently reproduced during the retest.

## Evidence

The initial investigation recorded horizontal overflow at the tested viewport size. The subsequent retest did not reproduce the behaviour.

## Conclusion

The original observation requires further investigation before it can be treated as a confirmed, reproducible defect.

## Recommendation

Repeat responsive layout testing across different mobile viewport sizes and browser conditions. If the issue reappears, inspect the affected elements for fixed widths, excessive margins, or other styling that may cause content to exceed the viewport.