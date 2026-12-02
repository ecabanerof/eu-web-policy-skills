# After review

These excerpts show what can be drafted from the [example facts](README.md).
Each finding carries the id of the [policy tell](../../skills/global-web-policies/references/policy-tells.md) it matches.
The handover records what the fictional operator still needs to complete.

## Terms and conditions excerpt

Alder Example Shop ("we", "us", or "our") sells the goods on this website.
You can cancel your order within 14 days after the day you receive it, without giving a reason.
Send a clear statement of your decision to orders@alder-example.example.
You then have another 14 days to send the goods back.
If your item is faulty or differs from what you ordered, contact us at the same address for help with your statutory rights.
Changes to these terms apply only to orders placed after we publish them.

## Privacy policy excerpt

We use your order details to take and fulfil your purchase and your contact form details to answer your enquiry.
Our payment provider collects your card details at checkout.
Our delivery partner receives the recipient's name and delivery address to deliver your order.

## Cookie policy excerpt

Optional analytics starts after you choose to allow it.
Open **Cookie settings** in the footer to reject analytics or change or withdraw your choice.

## Findings

| Rule | Found | Fixed | Held |
| --- | --- | --- | --- |
| P1 statutory rights waived away | 1 | 1 | Return address and return costs |
| P2 consent by browsing | 1 | 1 | |
| P3 purposes nobody can check | 1 | 1 | |
| P4 unnamed recipients | 1 | 1 | |
| P5 open-ended retention | 1 | | Retention periods |
| P6 reassurance filler | 1 | 1 | |
| P7 unverified compliance claim | 1 | 1 | |
| P8 repealed transfer mechanism | 1 | | Analytics provider location and transfer safeguard |
| P9 template leftover | 1 | | Legal name and geographic address |
| P10 changes without notice | 1 | 1 | |
| P11 text contradicts the site | 1 | 1 | |

```text
"All sales are final." → "You can cancel your order within 14 days after the day you receive it, without giving a reason." (P1)
"By continuing to browse this website, you agree to our cookies." → "Optional analytics starts after you choose to allow it." (P2)
"We may change these terms at any time without notice." → "Changes to these terms apply only to orders placed after we publish them." (P10)
"We only use strictly necessary cookies." → removed, because the site also runs optional analytics (P11)
"[COMPANY NAME] Ltd ("we", "us", "our") operates this website." → "Alder Example Shop ("we", "us", or "our") sells the goods on this website." with the legal name held (P9)
```

## Handover

| Item | Status | What the operator needs to check |
| --- | --- | --- |
| Terms | Hold for verification | Confirm the seller's legal name and geographic address (P9), the return address and which return costs the buyer pays (P1), the cancellation information and model form, and the refund process before publishing |
| Privacy | Hold for verification | Complete the controller details, legal basis per purpose, retention periods (P5), and the analytics provider's location and transfer safeguard (P8) with verified facts, then add the rights, complaint and remaining notice requirements |
| Cookies | Hold for verification | Record the analytics provider, identifiers, and lifetimes, and confirm the inventory across the routes in scope. If the analytics is first-party, statistical only and used to improve the site, the UK exception in PECR Schedule A1 may allow it with clear information and a free way to object; the consent flow the site uses now is also lawful |

Primary sources for this example cover distance selling, returns, privacy information, and storage and access. [UK distance selling](https://www.gov.uk/online-and-distance-selling-for-businesses) · [UK returns and refunds](https://www.gov.uk/accepting-returns-and-giving-refunds) · [ICO right to be informed](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/individual-rights/right-to-be-informed/) · [ICO storage and access rules](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-the-use-of-storage-and-access-technologies/what-are-the-pecr-rules) · [PECR Schedule A1](https://www.legislation.gov.uk/ukpga/2025/18/schedule/12)
