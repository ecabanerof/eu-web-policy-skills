# Worked example for a small UK online shop

This fictional example shows how to review existing terms, privacy, and cookie copy with `global-web-policies`.
The draft is based on the facts below and covers only the excerpts shown.

## What the reviewer receives

- **Market and offer.** Alder Example Shop sells ordinary, non-personalised stationery to consumers in the United Kingdom.
  The checkout shows the seller, total price, and delivery charge before the order is placed.
  Each order arrives in a single shipment, and the shop handles cancellations and order problems at `orders@alder-example.example`.
- **Orders and enquiries.** The shop uses order details to take and fulfil orders and uses contact form details to answer enquiries.
  The payment provider handles card entry, and the delivery partner receives the recipient name and address.
  The shop has no mailing list.
- **Tracking.** Staging evidence shows that optional analytics starts only after the visitor allows it.
  The footer has a working **Cookie settings** control.
  Rejecting analytics keeps it off, and withdrawing permission stops further analytics requests on the tested routes.
- **Open items.** The seller's legal name and geographic address, the postal return address, the retention periods for order and enquiry data, and the analytics provider, its location, identifiers, and lifetimes still need confirmation.

## Try the review

> Use global-web-policies to review the three policy excerpts for this UK online shop.
> Use the supplied business facts and check current official sources.
> Return proposed wording, explain what should be removed or replaced, and list the facts still needed before the complete policies can be published.

[Before review](before.md) · [After review](after.md)

## What changes during the review

| Before | Tell | Treatment | Reason |
| --- | --- | --- | --- |
| `[COMPANY NAME] Ltd` | P9 | Replace the placeholder with the seller shown at checkout, keep the "we", "us" and "our" definitions, and hold the legal name and address | The trader's identity and geographic address are required before a distance contract |
| Blanket ban on returns | P1 | Replace with the change-of-mind cancellation right and a separate route for faulty orders | The shop sells ordinary goods online to UK consumers, who cannot waive these rights |
| Changes at any time without notice | P10 | Apply changes only to later orders | A one-off sale cannot be altered after the contract is made |
| Privacy reassurance and "fully GDPR compliant" | P6, P7 | Remove | Filler and an unsupported compliance claim |
| Broad marketing and partner claims | P3, P4 | Remove the mailing-list implication and describe the actual order and enquiry purposes and recipients | The supplied facts support specific purposes and recipients |
| "As long as necessary" | P5 | Hold for the operator | A period or concrete criteria is required and none is confirmed |
| EU-US Privacy Shield | P8 | Remove and hold the transfer mechanism | Privacy Shield was invalidated in 2020 and the analytics provider's location is unknown |
| Consent through continued browsing | P2 | Replace with the observed analytics choice and the route to reopen settings | Staging evidence shows a deliberate choice controls analytics |
| "Only strictly necessary cookies" | P11 | Remove | The site also runs optional analytics |

When reviewing the terms excerpt, apply P9 to `[COMPANY NAME] Ltd` and hold the seller's legal name for verification.
The accompanying definitions of "we", "us" and "our" are acceptable once the seller is correctly identified and can be preserved if used consistently.
