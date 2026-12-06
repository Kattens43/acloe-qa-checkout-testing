Hi Hannah,

I would not enable the checkout for every shop on Friday. The pilot has release-blocking risks: declined payments are recorded as paid, repeat clicks can create duplicate orders, promo codes can stack, and customer names are inserted into HTML unsafely. Please hold rollout until payment state, duplicate submission and input handling are fixed and retested. Also correct the conditional Manchester delivery fee and mobile layout before widening access. For existing orders, reconcile order records against payment-provider outcomes before telling customers an order is confirmed; contact anyone affected with a clear status and refund/correction plan. The current demo simulates payment, so production payment records must be checked separately.

Regards,
QA
