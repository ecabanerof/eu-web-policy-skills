# Policy tells

Baseline checked on 2 December 2026.
This catalogue is identical in every skill folder of this repository so that each skill works when installed on its own.

A tell is wording that usually signals a legal defect or a gap between the policy and the site.
A tell is a lead, not a conclusion.
Confirm the applicable rule for the selected market and the site facts before changing the text.
The goal is wording that meets the applicable law and matches what the site actually does, not shorter wording.

## How to use the catalogue

1. Tag catalogue findings with their ids, for example `P5`, in the review and the handover.
   Report other findings with the site evidence and applicable rules.
2. Classify each finding by its effect:
   **breach** when the wording conflicts with a binding rule that applies,
   **gap** when a required element is missing,
   **mismatch** when the text contradicts the observed site,
   **clarity** when the wording is lawful but obscures required information.
3. Replace the tell with wording that contains every element the applicable rule requires.
   A deletion is a fix only when no legal requirement depends on the deleted text.
4. Never fill a required element with an invented fact.
   When the fact is unknown, keep a placeholder outside the public text and mark the item **hold for verification**.
5. Report a table with `Rule | Found | Fixed | Held`, then each rewritten sentence as `"before" → "after" (Pn)`.

## Catalogue

| Id | Tell | Typical wording | Document |
| --- | --- | --- | --- |
| P1 | Statutory rights waived away | "All sales are final", "No refunds" | Terms |
| P2 | Consent by browsing or by default | "By continuing to browse, you accept our cookies" | Cookies |
| P3 | Purposes nobody can check | "to improve our services", "for business purposes" | Privacy |
| P4 | Unnamed recipients | "trusted partners", "selected third parties" | Privacy |
| P5 | Open-ended retention | "for as long as necessary" | Privacy |
| P6 | Reassurance filler | "We take your privacy very seriously" | Any |
| P7 | Unverified compliance or security claims | "fully GDPR compliant", "100% secure", "we never sell your data" | Any |
| P8 | Wrong-market or repealed law | EU-US Privacy Shield, Directive 95/46/EC, a link to the EU ODR platform | Any |
| P9 | Template leftovers and missing operator identity | `[COMPANY NAME]`, a newsletter or app the site does not have | Any |
| P10 | Changes without notice | "We may change these terms at any time without notice" | Terms, Privacy |
| P11 | Text that contradicts the site or itself | "We only use strictly necessary cookies" while an analytics tag loads, or a period stated differently in two sections | Any |
| P12 | Blanket liability exclusions | "We are not liable for any loss or damage" | Terms |
| P13 | Governing law or dispute terms that remove consumer protection | "governed exclusively by the laws of Delaware", mandatory arbitration, a class action waiver | Terms |
| P14 | Incomplete or conditioned rights | No right to object, or "contact us before complaining to a regulator" | Privacy |
| P15 | Missing accessibility information for consumer e-commerce | No description of how the online shop meets accessibility requirements | Terms |
| P16 | Legal terms narrowed below their statutory meaning | "We do not sell your data for money" | Privacy, Cookies |

## P1 Statutory rights waived away

- **Why it fails.**
  For EU distance contracts within scope, [Consumer Rights Directive 2011/83/EU](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02011L0083-20260927) Article 9 generally provides 14 days to withdraw.
  Check scope, Article 16 exceptions and national implementation before applying the rule.
  Remedies for non-conforming goods under [Sale of Goods Directive 2019/771](https://eur-lex.europa.eu/eli/dir/2019/771/oj) cannot be excluded to the consumer's detriment under Article 21.
  In the UK, see the [Consumer Contracts Regulations 2013](https://www.legislation.gov.uk/uksi/2013/3134/contents) regulations 29 to 38 and [Consumer Rights Act 2015](https://www.legislation.gov.uk/ukpga/2015/15/contents) section 31.
- **Compliant text contains.**
  Which purchases are covered, the period and the event that starts it, how to withdraw (a clear statement, the model form, and the online withdrawal function where Article 11a of the Consumer Rights Directive applies), who pays return costs, and the refund deadline.
  A separate statement of the legal guarantee of conformity and how to report a faulty or wrong item.
  An exception is named only when it applies to the actual product, with its conditions.
- **Hold when.**
  The return address, the return-cost decision, or the coverage of an exception is not verified.

## P2 Consent by browsing or by default

- **Why it fails.**
  Storage or access on a device needs prior consent unless an exemption applies, under [ePrivacy Directive 2002/58/EC](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02002L0058-20091219) Article 5(3).
  Consent must be an unambiguous, affirmative act under [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/) Articles 4(11) and 7.
  The [EDPB consent guidelines 05/2020](https://www.edpb.europa.eu/documents/guideline/guidelines-052020-on-consent-under-regulation-2016679_en) state that scrolling or continued browsing is not a clear affirmative action, and [CJEU Planet49, C-673/17](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62017CJ0673) rejects preselected boxes.
- **UK difference.**
  Since 5 February 2026, [Data (Use and Access) Act 2025, Schedule 12](https://www.legislation.gov.uk/ukpga/2025/18/schedule/12) inserts Schedule A1 into PECR.
  Apply the [ICO guidance on the exceptions](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-the-use-of-storage-and-access-technologies/what-are-the-exceptions/) to verify the conditions for statistical purposes and appearance or functionality settings, including clear information and a simple, free means of objecting.
  Advertising and other non-exempt purposes still need consent.
- **Compliant text contains.**
  Each purpose, what starts before any choice and why it is exempt, what starts only after consent or only until an objection, and how to change or withdraw the choice using the real control.
- **Hold when.**
  There is no observation of what loads before a choice and after each choice.

## P3 Purposes nobody can check

- **Why it fails.**
  Purposes must be specified and explicit under GDPR Article 5(1)(b), and the notice must state each purpose with its legal basis under Articles 13(1)(c) and 14(1)(c).
  The [transparency guidelines](https://www.edpb.europa.eu/documents/guideline/article-29-working-party-guidelines-on-transparency-under-regulation-2016679_en) give "we may use your personal data to develop new services" as an example of poor practice.
- **Compliant text contains.**
  One entry per purpose with the data used, the legal basis, and the specific legitimate interest when Article 6(1)(f) is relied on.
- **Hold when.**
  A purpose or its legal basis is not supported by the processing map.

## P4 Unnamed recipients

- **Why it fails.**
  GDPR Articles 13(1)(e) and 14(1)(e) require the recipients or categories of recipients.
  The transparency guidelines expect named recipients or categories specific enough to show the type of recipient, its activity, sector and location.
- **Compliant text contains.**
  Each recipient or a precise category with its role, for example "our payment provider, which processes card payments as an independent controller".
- **Hold when.**
  The provider list or the role of a provider is unknown.

## P5 Open-ended retention

- **Why it fails.**
  GDPR Article 13(2)(a) requires the period or the criteria used to determine it.
  The transparency guidelines state that a generic "as long as necessary" is not sufficient.
- **Compliant text contains.**
  A period per purpose, or concrete criteria such as the end of the contract plus a statutory limitation or record-keeping period that applies to the operator.
- **Hold when.**
  The real retention settings or the applicable record-keeping duty are not confirmed.
  Never state a period that the operator has not confirmed.

## P6 Reassurance filler

- **Why it matters.**
  This is a **clarity** finding, not a breach on its own.
  GDPR Article 12(1) requires concise, transparent and intelligible information, and filler pushes the required elements further down.
- **Keep useful definitions.**
  Preserve short, accurate definitions that clarify who is speaking or what the document covers.
  A verified legal name followed by its trading name and ("we", "us", or "our"), or a specified site defined as the "Website", is a valid drafting choice.
  For example, keep `Alder Stationery Ltd, trading as Alder Paper ("Alder Paper", "we", "us", or "our")` when the names and scope are verified.
  Flag wording for clarity only when it obscures the meaning, and use P9 or P11 if the definition hides the responsible entity or conflicts with another statement.
- **Fix.**
  Remove unsupported reassurance while keeping any factual content that helps readers understand the policy.

## P7 Unverified compliance or security claims

- **Why it fails.**
  An unsupported claim can be a misleading action under [Unfair Commercial Practices Directive 2005/29/EC](https://eur-lex.europa.eu/eli/dir/2005/29/oj) Article 6, and in the UK under the [Digital Markets, Competition and Consumers Act 2024, Part 4, Chapter 1](https://www.legislation.gov.uk/ukpga/2024/13/part/4/chapter/1), in force since 6 April 2025.
  A claim of GDPR certification is only accurate for a certification under GDPR Article 42.
- **Compliant text contains.**
  The specific measures or commitments the operator can evidence, such as "card details are entered on our payment provider's page and never reach our servers".
- **Hold when.**
  The operator cannot provide evidence for the claim.

## P8 Wrong-market or repealed law

- **Why it fails.**
  Citing a repealed or invalid mechanism misinforms people about their rights and the safeguards used.
  The EU-US Privacy Shield was invalidated by [CJEU Schrems II, C-311/18](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62018CJ0311) on 16 July 2020.
  [Directive 95/46/EC](https://eur-lex.europa.eu/eli/dir/1995/46/oj) was repealed by the GDPR from 25 May 2018.
  The EU ODR platform was discontinued and its regulation repealed from 20 July 2025 by [Regulation 2024/3228](https://eur-lex.europa.eu/eli/reg/2024/3228/oj).
  GDPR article numbers on a site outside its territorial scope, or a state privacy law on a site that does not meet its thresholds, also count.
- **Compliant text contains.**
  The verified current mechanism for each transfer, such as an [adequacy decision](https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/adequacy-decisions_en), including the [EU-US Data Privacy Framework decision 2023/1795](https://eur-lex.europa.eu/eli/dec_impl/2023/1795/oj) only for recipients on the certified list, or the [standard contractual clauses 2021/914](https://eur-lex.europa.eu/eli/dec_impl/2021/914/oj), and how to obtain a copy of the safeguards where required.
  Check the status of any pending challenge to an adequacy decision on the date of review.
- **Hold when.**
  The recipient's location, certification or transfer mechanism is not verified.

## P9 Template leftovers and missing operator identity

- **Why it fails.**
  The provider must disclose its name, geographic address and contact details under [E-Commerce Directive 2000/31/EC](https://eur-lex.europa.eu/eli/dir/2000/31/oj) Article 5, and a trader must give its identity and address before a distance contract under Consumer Rights Directive Article 6(1)(b) and (c).
  The controller's identity and contact details are required by GDPR Article 13(1)(a).
  Copy about features the site does not have misinforms the reader.
- **What is not the tell.**
  In `[COMPANY NAME] Ltd ("we", "us", "our")`, only the placeholder is the problem.
  Replace it with the verified legal name and keep the defined terms, for example `Alder Stationery Ltd, trading as Alder Paper ("Alder Paper", "we", "us", or "our")`.
- **Compliant text contains.**
  The verified legal name, geographic address, contact channels, and registry and tax details where required, and only sections for features the site actually offers.
  When a brand or shorthand is defined, check that it clearly refers to the responsible legal entity for the document's scope.
  Where different entities are responsible for different activities or markets, identify which entity is responsible for each.
- **Hold when.**
  A required operator detail or the claimed relationship between a brand and a legal entity cannot be verified.

## P10 Changes without notice

- **Why it fails.**
  Terms that let the trader alter the contract unilaterally without a valid reason specified in the contract are indicatively unfair under [Unfair Contract Terms Directive 93/13/EEC](https://eur-lex.europa.eu/eli/dir/1993/13/oj), Annex points 1(j) and 1(k), and in the UK under Consumer Rights Act 2015 Schedule 2.
  Changes to digital content or services are limited by [Directive 2019/770](https://eur-lex.europa.eu/eli/dir/2019/770/oj) Article 19.
  A new processing purpose requires information before the processing under GDPR Article 13(3).
- **Compliant text contains.**
  For one-off sales, that changes apply only to orders placed after publication.
  For ongoing contracts, the valid reasons for change, the advance notice and how it is given, and the right to end the contract before the change applies.

## P11 Text that contradicts the site or itself

- **Why it fails.**
  A notice that does not describe the actual processing breaches the transparency principle in GDPR Article 5(1)(a) and the information duties in Articles 13 and 14.
  A cookie notice that misstates what loads defeats informed consent under ePrivacy Article 5(3).
  A statement about a checkout, refund or feature that the site does not follow can be a misleading action.
  Two documents or sections that give different facts leave the reader unable to know which applies, for example a consent choice remembered for 12 months in one place and 24 months in another, or a cookie listed under analytics whose described purpose is functional.
- **Compliant text contains.**
  Wording derived from observed behaviour on the routes in scope, with the observation recorded in the handover.
  Each period, provider, category and contact stated the same way everywhere it appears across the terms, privacy policy, cookie policy and banner.
- **Hold when.**
  A contradiction between two documents or sections is confirmed by the text alone, so report it as a finding.
  Hold only the choice of the correct value until the operator or the evidence confirms it.
  A claim about what the site does needs runtime or configuration evidence, and without it provide a test plan.

## P12 Blanket liability exclusions

- **Why it fails.**
  Excluding liability for death or personal injury, or inappropriately excluding the consumer's rights for non-performance, is indicatively unfair under Unfair Contract Terms Directive Annex points 1(a) and 1(b).
  In the UK, Consumer Rights Act 2015 section 65 prevents excluding liability for death or personal injury caused by negligence, and section 31 protects goods rights.
- **Compliant text contains.**
  Any limitation stated together with what it does not limit: statutory consumer rights, death or personal injury caused by negligence, fraud, and any other liability that the applicable law does not allow to be limited.
  For B2B terms, a limitation fitted to the national reasonableness or fairness test.

## P13 Governing law or dispute terms that remove consumer protection

- **Why it fails.**
  A choice of law cannot deprive a consumer of the mandatory protection of the law of their habitual residence under [Rome I](https://eur-lex.europa.eu/eli/reg/2008/593/oj) Article 6(2).
  [CJEU Amazon, C-191/15](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62015CJ0191) treats a clause that misleads consumers into thinking only the chosen law applies as unfair.
  A consumer can only be sued in the courts of their domicile under [Brussels I bis](https://eur-lex.europa.eu/eli/reg/2012/1215/oj) Article 18(2).
  Terms that exclude or hinder the consumer's right to take legal action, in particular by requiring arbitration not covered by legal provisions, are indicatively unfair under Unfair Contract Terms Directive Annex point 1(q), and in the UK under Consumer Rights Act 2015 Schedule 2 paragraph 20.
  In the UK, a pre-dispute arbitration agreement is unfair for a consumer claim up to the amount set under [Arbitration Act 1996 section 91](https://www.legislation.gov.uk/ukpga/1996/23/section/91).
  Class action waivers and shortened limitation periods drafted for US business terms need the same review before they reach consumers.
- **Compliant text contains.**
  The chosen law, a statement that the consumer keeps the protection of the mandatory rules of their country of residence, and the courts available to the consumer.
  Any arbitration, class waiver or shortened claim period limited to business users or to markets where it has been verified for consumers, with the consumer's court route stated.

## P14 Incomplete or conditioned rights

- **Why it fails.**
  GDPR Article 13(2)(b) to (d) requires the applicable rights, the right to withdraw consent, and the right to complain to a supervisory authority.
  The right to object under Article 21 must be brought to the person's attention explicitly and separately from other information, under Article 21(4).
  A requirement to contact the controller before complaining to a regulator has no basis in Article 77.
- **UK difference.**
  Since 19 June 2026, [Data Protection Act 2018 section 164A](https://www.legislation.gov.uk/ukpga/2025/18/section/103) requires controllers to facilitate complaints, for example with an electronic complaint form, and to acknowledge them within 30 days.
  Describe that route without presenting it as a condition for complaining to the ICO.
- **Compliant text contains.**
  Each right that applies to the processing, how to exercise it, a separate statement of the right to object where Article 21 applies, how to withdraw consent, and the competent authority.

## P15 Missing accessibility information for consumer e-commerce

- **Why it fails.**
  Since 28 June 2025, providers of e-commerce services to consumers in the EU must meet the [European Accessibility Act, Directive 2019/882](https://eur-lex.europa.eu/eli/dir/2019/882/oj), and Article 13(2) with Annex V requires information on how the service meets the accessibility requirements, in the general terms and conditions or an equivalent document.
  Microenterprises providing services are exempt under Article 4(5).
  Check the national transposition for the market.
- **Compliant text contains.**
  A general description of the service, the explanations needed to understand how it operates, and how it meets the applicable accessibility requirements, or a link to an equivalent accessibility statement that contains them.
- **Hold when.**
  The operator's size, the market, or the accessibility assessment is not verified.

## P16 Legal terms narrowed below their statutory meaning

- **Why it fails.**
  A policy that defines a regulated term more narrowly than the law describes a practice the law covers as if it were outside it.
  Under the [California Consumer Privacy Act, Civil Code section 1798.140](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CIV&sectionNum=1798.140), a sale includes disclosure for "other valuable consideration", not only money, and sharing covers disclosure for cross-context behavioural advertising whether or not anything is paid.
  Check whether any disclosure meets the relevant statutory definition or an exception, including the consideration, advertising purpose, and role of each recipient.
  Assess the overall impression of the notice and make the statutory disclosures and controls prominent where required.
  Where GDPR applies, check recipient disclosures under Article 13(1)(e) separately from the California definitions.
- **Compliant text contains.**
  The statutory term used with its legal meaning, a plain statement of whether the practice occurs, the categories of data and recipients involved, and the opt-out or other control the law requires.
- **Hold when.**
  The recipient's role, its contract terms or the applicable state law threshold is not verified.
