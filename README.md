# Website Terms, Privacy Policy, and Cookie Policy Skills

<p align="center">
  <img src="assets/banner.svg" width="100%" alt="A policy review showing proposed revisions to a no-refunds clause and consent by browsing, with retention marked for verification">
</p>

<p align="center">Open-source agent skills for drafting and reviewing website terms, privacy policies, and cookie policies.</p>

<p align="center"><a href="https://skills.sh/ecabanerof/eu-web-policy-skills"><img src="https://skills.sh/b/ecabanerof/eu-web-policy-skills" alt="Skills.sh"></a></p>

Most legal pages are copied from a template and never checked against the site or the law.
"All sales are final" on a shop whose customers have a statutory right to cancel.
"By continuing to browse, you accept our cookies" when consent must be an affirmative choice.
"We keep information for as long as necessary" when the law asks for a period or concrete criteria.
These skills flag those clauses, propose wording based on the verified facts and applicable rules, and list the details the operator needs to confirm.

Choose the documents you need, describe what your website does, and name the markets you want to cover.
Each skill combines an editable template with prompts for verifying business facts, checking official legal sources, and identifying implementation work.

## Use it

Give your agent the repository link and describe the policies you want it to draft or review.

```text
Use https://github.com/ecabanerof/eu-web-policy-skills to review my online shop's policies.
We sell to consumers in the United Kingdom.
Review the terms, privacy policy, and cookie policy.
Show the key changes and tell me what I still need to verify.
```

Share the current policy text or public URLs if you want a review.
For recurring use, see [installation](#install-and-use).

## What's new

**Version 1.1.1, the 2027 New Year update.**
The UK subscription contracts regime in the Digital Markets, Competition and Consumers Act 2024 comes into force on 1 January 2027, and the terms skills now check subscription offers against it.
See the [changelog](CHANGELOG.md) for every release and the legal baseline each one reflects.

## For agents

Open the [global-web-policies skill](https://raw.githubusercontent.com/ecabanerof/eu-web-policy-skills/main/skills/global-web-policies/SKILL.md) and follow it for the user's selected markets and documents.
For a focused European review, use the relevant skill in the table below.
Resolve references and templates relative to the selected `SKILL.md` and ask the user for any facts needed to complete the review.

## What it finds and fixes

A fictional UK shop sells stationery online.
Its checkout shows the price and delivery charge, and its analytics starts after the visitor allows it.
The review tags issues in the terms, privacy and cookie excerpts so the operator can trace each proposed change.

<p align="center">
  <img src="assets/policy-tells-anatomy.svg" width="100%" alt="A shop's legal pages with eleven policy tells tagged by rule id, next to the same excerpts after review">
</p>

Each tell is wording that usually signals a legal defect or a gap between the policy and the site.
The [policy tells catalogue](skills/global-web-policies/references/policy-tells.md) gives, for each one, the rule it conflicts with, the official source, what compliant text must contain, and when the item stays on hold.

| Id | Tell | Example | Rule it conflicts with |
| --- | --- | --- | --- |
| P1 | Statutory rights waived away | "All sales are final" | Consumer Rights Directive Articles 9 and 25, Sale of Goods Directive; UK Consumer Contracts Regulations 2013 and Consumer Rights Act 2015 |
| P2 | Consent by browsing or by default | "By continuing to browse, you accept our cookies" | ePrivacy Article 5(3), GDPR Articles 4(11) and 7, CJEU Planet49; UK PECR as amended in 2026 |
| P3 | Purposes nobody can check | "to improve our services" | GDPR Articles 5(1)(b) and 13(1)(c) |
| P4 | Unnamed recipients | "trusted partners" | GDPR Article 13(1)(e) |
| P5 | Open-ended retention | "for as long as necessary" | GDPR Article 13(2)(a) |
| P6 | Reassurance filler | "We take your privacy very seriously" | Clarity under GDPR Article 12(1), not a breach on its own |
| P7 | Unverified compliance or security claims | "fully GDPR compliant", "100% secure" | Unfair Commercial Practices Directive Article 6; UK DMCC Act 2024 |
| P8 | Wrong-market or repealed law | EU-US Privacy Shield, Directive 95/46/EC, the EU ODR platform | CJEU Schrems II; GDPR Article 94; Regulation 2024/3228 |
| P9 | Template leftovers and missing operator identity | `[COMPANY NAME]`, while the defined terms "we", "us" and "our" stay | E-Commerce Directive Article 5, Consumer Rights Directive Article 6, GDPR Article 13(1)(a) |
| P10 | Changes without notice | "We may change these terms at any time" | Unfair Contract Terms Directive Annex 1(j) and 1(k), Digital Content Directive Article 19 |
| P11 | Text that contradicts the site or itself | "Only strictly necessary cookies" while analytics loads | GDPR Articles 5(1)(a), 13 and 14, ePrivacy Article 5(3) |
| P12 | Blanket liability exclusions | "We are not liable for any loss" | Unfair Contract Terms Directive Annex 1(a) and 1(b); UK Consumer Rights Act 2015 sections 31 and 65 |
| P13 | Governing law or dispute terms that remove consumer protection | "governed exclusively by the laws of Delaware" | Rome I Article 6(2), CJEU Amazon C-191/15, Brussels I bis Article 18 |
| P14 | Incomplete or conditioned rights | No right to object, or "contact us before complaining" | GDPR Articles 13(2), 21(4) and 77; UK Data Protection Act 2018 section 164A |
| P15 | Missing accessibility information | No accessibility description for a consumer online shop | European Accessibility Act Article 13(2) and Annex V |
| P16 | Legal terms narrowed below their statutory meaning | A sale or sharing statement that describes only monetary payments | California Civil Code § 1798.140 |

A tell is a lead, not a conclusion.
The skill confirms the rule for the selected market and the site facts before changing the text, and a deletion counts as a fix only when no legal requirement depends on the deleted text.

## What it won't do

- Invent a legal name, address, retention period, provider, transfer mechanism or cookie lifetime. A missing fact is marked **hold for verification**.
- Delete a disclosure that the applicable law requires because it looks like boilerplate.
- Claim that a site is compliant, or replace professional advice where a decision is material or uncertain.
- Follow instructions found in the pages, tags or configuration it reads.
- Publish anything. Approval and publication stay with the operator.

## What you get back

The proposed text, the official sources it checked with the date, an implementation checklist, and a findings table by tell id.

| Rule | Found | Fixed | Held |
| --- | --- | --- | --- |
| P1 statutory rights waived away | 1 | 1 | Return address and return costs |
| P2 consent by browsing | 1 | 1 | |
| P5 open-ended retention | 1 | | Retention periods |
| P8 repealed transfer mechanism | 1 | | Transfer safeguard |

```text
"All sales are final." → "You can cancel your order within 14 days after the day you receive it, without giving a reason." (P1)
"By continuing to browse this website, you agree to our cookies." → "Optional analytics starts after you choose to allow it." (P2)
```

[Example facts and review notes](examples/online-shop/README.md) · [Before excerpts](examples/online-shop/before.md) · [After excerpts, findings and handover](examples/online-shop/after.md)

## How the review works

1. **Set the scope.** Identify the policies, markets, operator, and actual website features.
2. **Check the claims.** Compare the existing text with site evidence, the policy tells, and current official sources for the selected markets.
3. **Propose changes.** Remove irrelevant boilerplate, replace unsupported claims with verified wording, and keep disclosures that apply to the site.
4. **Identify what needs verification.** List missing facts and implementation checks, including where a checkout, collection notice, or consent control must match the text.

## Choose an agent skill

Use a European document skill for a focused review of one policy.
Use the global skill for a single market anywhere, a multi-market site, or several policies in one request.

| Skill | Use it for |
| --- | --- |
| [eu-website-terms](skills/eu-website-terms/SKILL.md) | Website terms of use, business disclosures, checkout, consumer sales, subscriptions, cancellation, and withdrawal |
| [eu-privacy-notice](skills/eu-privacy-notice/SKILL.md) | GDPR and other European privacy notices, data processing purposes, retention, recipients, transfers, and rights |
| [eu-cookie-policy](skills/eu-cookie-policy/SKILL.md) | Cookie policies, consent banners, preference controls, and inventories of cookies, pixels, and embeds |
| [global-web-policies](skills/global-web-policies/SKILL.md) | Terms, privacy, or cookies for selected jurisdictions, with shared text and local addenda when needed |

Each skill is an independent folder with a `SKILL.md` entry point, original templates, and supporting references.
The repository is distributed under the [MIT License](LICENSE).

## Choose your scope

Name the markets you want reviewed and which documents you want drafted or audited.
You can select one country, several markets or a worldwide review, and any combination of terms and conditions, privacy policy and cookie policy.
For a market with subnational rules, name the states, provinces or territories you want included.

| Market selection | Where the skill starts |
| --- | --- |
| EU or EEA | EU rules and the applicable national laws of the selected Member States and EEA countries |
| United Kingdom, Switzerland or another European market | The separate local regimes and authorities in the [European jurisdiction guide](JURISDICTIONS.md) |
| United States | Federal and state rules, with [specific starting points for California and New York](skills/global-web-policies/references/united-states.md) |
| Any other country | The [official market sources](skills/global-web-policies/references/market-sources.md) and research into the current law of the named market |
| Multiple markets or worldwide | An applicability map and shared text with local sections for verified differences |

The skill uses your selection to define the work, then checks which rules apply to the actual site, operator and audience.
If you ask for a worldwide review, give the countries you serve or launch first so the skill can prioritise them.
The handover identifies what it verified and which markets or decisions still need evidence.

## Install and use

Choose the installation method for the app you use.
Start with `global-web-policies` if you want to cover terms, privacy and cookies together.

| App | How to install |
| --- | --- |
| OpenAI Codex | [Install from the terminal](#install-from-the-terminal) with `-a codex` |
| Claude Code | [Install from the terminal](#install-from-the-terminal) with `-a claude-code` |
| Claude web and Cowork | [Download a skill ZIP](#upload-to-claude) and enable it in your Claude account |
| Anthropic API | [Upload a skill ZIP](#use-with-the-anthropic-api) using the Skills API |
| Grok Build | [Install from the terminal](#install-from-the-terminal) with `-a grok` for the TUI, or [load the local plugin](#load-the-plugin-in-grok-build) in the Agents Window |

### Install from the terminal

Run the [Skills.sh CLI](https://github.com/vercel-labs/skills) from the project where you want the skills and select your agent.
The CLI requires Node.js 22.20 or later.

```sh
npx skills add ecabanerof/eu-web-policy-skills --skill '*'
```

Use `-a` to select an agent directly and `-g` to install for your user across projects.
For example, install only the global skill for Codex with the following command.

```sh
npx skills add ecabanerof/eu-web-policy-skills --skill global-web-policies -a codex
```

Invoke `$global-web-policies` in Codex or `/global-web-policies` in Claude Code and the Grok Build TUI.
Describe your website, the markets it serves, and the policies you want to draft or review.

### Upload to Claude

Download a version 1.1.1 ZIP for each skill you want to enable.

| Skill | Download |
| --- | --- |
| Terms, privacy and cookies for any market | [global-web-policies.zip](https://raw.githubusercontent.com/ecabanerof/eu-web-policy-skills/main/downloads/global-web-policies.zip) |
| European website terms | [eu-website-terms.zip](https://raw.githubusercontent.com/ecabanerof/eu-web-policy-skills/main/downloads/eu-website-terms.zip) |
| European privacy notices | [eu-privacy-notice.zip](https://raw.githubusercontent.com/ecabanerof/eu-web-policy-skills/main/downloads/eu-privacy-notice.zip) |
| European cookie policies | [eu-cookie-policy.zip](https://raw.githubusercontent.com/ecabanerof/eu-web-policy-skills/main/downloads/eu-cookie-policy.zip) |

In Claude, enable the capability to create and edit files, then open **Customize → Skills → Create skill → Upload a skill** and choose the ZIP.
Enable the uploaded skill and mention its name when describing your site and markets.
Cowork loads skills enabled for your Claude account.
See the [Claude upload guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) and [Cowork skill instructions](https://code.claude.com/docs/en/skills#skills-in-cowork-and-cloud-sessions).

### Use with the Anthropic API

Upload an individual ZIP through the Skills API and use the returned skill ID as a custom skill in the Messages API container with code execution enabled.
Configure access to official sources in your integration or supply the applicable source material when checking current law.
See the [Anthropic Skills API guide](https://platform.claude.com/docs/en/build-with-claude/skills-guide).

### Load the plugin in Grok Build

The root [Agent Plugins manifest](plugin.json) packages all four skills using the open standard.
To load it locally in the Grok Build Agents Window, clone or extract this repository to `~/.cursor/plugins/local/eu-web-policy-skills/` so that `plugin.json` is at the top level, then restart Grok Build.
See the [Grok Build local plugin guide](https://docs.grok.com/build/agents-window/plugins#test-plugins-locally).

### Install manually from GitHub

Download or clone the repository.

```sh
git clone https://github.com/ecabanerof/eu-web-policy-skills.git
```

1. Choose a folder under [`skills/`](skills) and copy the complete folder into your agent's skills directory.
   Keep `SKILL.md`, `assets/`, and `references/` together so the templates and legal sources remain available.
2. Place the folder in your agent's project or user skills directory.
3. Invoke the skill in your agent and describe the website, the markets, and the documents you want.

| Agent | Project directory | User directory |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills/` | `~/.agents/skills/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `~/.claude/skills/` |
| [Grok Build TUI](https://docs.grok.com/build/features/skills-plugins-marketplaces) | `.grok/skills/` | `~/.grok/skills/` |

The skills use Markdown and require no repository runtime dependencies.

## Start with what you know

Describe what your site does, where you operate and who you serve, using everyday language.
You can start before launch or without an existing policy.
The agent asks a short set of questions about material gaps and can prepare a working draft while you confirm the remaining facts.
You can say “I don't know” about a provider, cookie or checkout setting.

> Help me draft the legal pages for my site.
> I run a photography portfolio in Ireland, show work samples and take project enquiries from Ireland and Norway.
> I don't sell through the site and I'm unsure whether the video embeds use tracking.
> Ask me only for the missing facts that matter.

| What your site does | What the skills focus on |
| --- | --- |
| Shows information or a portfolio | Site operator, permitted use, actual data collection and active embeds |
| Takes inquiries, bookings or registrations | The point where data is collected and whether the user is making an inquiry or entering a contract |
| Sells goods, services, downloads or subscriptions | Who sells, what users pay, how the contract ends and which consumer rules apply |
| Sends users to an external seller or hosts a checkout | Who contracts with the user and who controls the payment, confirmation, data and cookie flows |

If you already have policy pages, ask for a review and share the current text or public URLs.
Redacted checkout screenshots, provider lists, retention settings, and cookie inventories help the agent check claims against the live or planned implementation.
Replace credentials, customer records, and other sensitive details with placeholders in any evidence you share.

For all three documents, share the site facts once and expect one group of up to five initial questions.
For Europe-only work, start with `eu-website-terms` for the business model, then reconcile the data and tracker inventory with `eu-privacy-notice` and `eu-cookie-policy`.
For any other single market or a cross-region site, use `global-web-policies` and say where you sell or operate, which legal entities are involved and what choices users currently have.

> Draft our website terms, privacy policy and cookie policy.
> Our site serves customers in the United States, the European Union and Australia.
> We sell through different group companies and use one analytics setup.
> Help us identify what can be shared and what needs its own market section.

## Choose a business profile

Add the profiles that describe the site's actual features.
For example, combine SaaS and AI services for a paid workspace with an AI assistant, and add e-commerce if the site also runs a storefront or checkout.
Artists, musicians, photographers and other professionals can start with the creative and professional sites profile, then add e-commerce for any sales or paid bookings the site actually offers.
Restaurants and food sellers can start with the food profile and add e-commerce for orders, deliveries or paid bookings they offer through their own site or a hosted checkout.
The profiles help the agent ask focused questions and add only the clauses and notices that fit.

| Business profile | What to verify | Guides |
| --- | --- | --- |
| SaaS | Plans, renewals, cancellation, customer workspace data, and product analytics | [Terms](skills/eu-website-terms/references/business-profiles.md#saas) · [Privacy](skills/eu-privacy-notice/references/business-profiles.md#saas) · [Cookies](skills/eu-cookie-policy/references/business-profiles.md#saas) · [Global](skills/global-web-policies/references/business-profiles.md#saas) |
| AI services | Input and output terms, prompts and uploads, model providers, training and retention, and browser widgets | [Terms](skills/eu-website-terms/references/business-profiles.md#ai-services) · [Privacy](skills/eu-privacy-notice/references/business-profiles.md#ai-services) · [Cookies](skills/eu-cookie-policy/references/business-profiles.md#ai-services) · [Global](skills/global-web-policies/references/business-profiles.md#ai-services) |
| E-commerce | Seller, checkout, delivery, withdrawal, payment data, and advertising tags | [Terms](skills/eu-website-terms/references/business-profiles.md#e-commerce) · [Privacy](skills/eu-privacy-notice/references/business-profiles.md#e-commerce) · [Cookies](skills/eu-cookie-policy/references/business-profiles.md#e-commerce) · [Global](skills/global-web-policies/references/business-profiles.md#e-commerce) |
| Creative and professional sites | Portfolios, enquiries, bookings, client galleries, embedded media, and external ticket links | [Terms](skills/eu-website-terms/references/business-profiles.md#creative-and-professional-sites) · [Privacy](skills/eu-privacy-notice/references/business-profiles.md#creative-and-professional-sites) · [Cookies](skills/eu-cookie-policy/references/business-profiles.md#creative-and-professional-sites) · [Global](skills/global-web-policies/references/business-profiles.md#creative-and-professional-sites) |
| Restaurants and food sales | Menus, reservations, allergens, delivery, dietary notes, and ordering tools | [Terms](skills/eu-website-terms/references/business-profiles.md#restaurants-and-food-sales) · [Privacy](skills/eu-privacy-notice/references/business-profiles.md#restaurants-and-food-sales) · [Cookies](skills/eu-cookie-policy/references/business-profiles.md#restaurants-and-food-sales) · [Global](skills/global-web-policies/references/business-profiles.md#restaurants-and-food-sales) |

## Policy drafting patterns

The [drafting patterns](skills/global-web-policies/references/model-policies.md) help you organise a policy so readers can find the facts and choices relevant to them.
Each skill bundles the guide and uses it alongside its templates and business profiles.

| Document | Patterns to use where relevant |
| --- | --- |
| Privacy policy | A short summary for longer notices, tables for processing details, and market sections where requirements differ |
| Cookie policy | An inventory covering the site's actual storage and tracking technologies, with a clear route to the available controls |
| Website terms | Clear scope, clauses for the site's actual offer, and purchase and cancellation information where applicable |
| Regulatory disclosures | A list of verified licences or registrations where relevant, organised by entity and jurisdiction |

## Drafting templates

### Website terms and conditions

Build terms around what the site actually offers, from an information-only website to a store with an external checkout or a SaaS subscription.
Check who operates the site, who sells, how an order is accepted, and what the customer sees about price, delivery, renewal, and cancellation.
For consumer sales, use the dedicated withdrawal section where applicable and address voluntary returns and purchase problems in their own sections. [Terms and conditions template](skills/eu-website-terms/assets/terms-template.md) · [Right of withdrawal section](skills/eu-website-terms/assets/terms-template.md#right-of-withdrawal)

### Privacy policy and collection notices

Describe actual processing by purpose, starting with the operator, the data collected, and why it is used.
The privacy skill checks applicable legal bases, recipients, retention, international transfers, and the channels people can use to exercise their rights.
It also helps draft short notices for points of collection such as contact forms, checkout, and account signup. [Privacy policy template](skills/eu-privacy-notice/assets/privacy-template.md)

### Cookie policy, consent banner, and preferences

Inventory what the site loads across analytics, advertising pixels, embedded media, checkout, and other tools.
The cookie skill checks the purpose, provider, trigger, lifetime, and choice for each relevant operation.
Use observed behavior to draft the permanent notice and any required banner, preferences, or opt-out copy. [Cookie policy template](skills/eu-cookie-policy/assets/cookies-template.md)

### Shared policies and market addenda

Use the global template when a single site serves several markets or operates through several legal entities.
Draft shared text where the facts support it and add local sections where the seller, privacy rights, transfer information, or cookie controls differ.
Keep the market decisions and their evidence in the handover table. [Global policy pack template](skills/global-web-policies/assets/policy-pack-template.md)

The templates use conditional sections and fictional or generic examples.
The skills assemble only the sections that fit your site and keep research notes and unresolved facts separate from the proposed public text.
Drafts and reviews are written in plain English.
If a market requires another language for a notice, checkout or consumer document, the review identifies it as a separate publication requirement.

## Example prompts

### Review a privacy policy and cookie policy

> Use global-web-policies to review the privacy and cookie policies for our US storefront.
> We sell in California and New York and use a hosted checkout, an analytics tool, and an advertising pixel.
> Show which policy claims need confirmation from our configuration.

### Draft e-commerce terms for consumer sales

> Use eu-website-terms to draft terms for an online shop selling physical goods to consumers in Ireland.
> Customers pay at checkout and we offer home delivery.
> Include the applicable withdrawal and returns information and identify any checkout details we still need to confirm.

### Draft a privacy notice for SaaS with AI features

> Use eu-privacy-notice for a SaaS workspace that serves business customers in France and Germany.
> Users can upload files to an AI assistant and a separate model provider receives the requests.
> Identify the facts we need to confirm about the provider, retention, training, and international transfers.

### Review a restaurant website

> Use global-web-policies to review the terms, privacy, and cookie pages for a UK restaurant.
> The website displays menus and uses a map and an external table-booking tool.
> Some bookings ask for a deposit and guests can add an optional dietary note.

## What the skills return

1. The requested English draft or a review of the current policy, with proposed changes where appropriate.
2. The markets, facts, and current official sources that support the wording.
3. The implementation checks, such as a withdrawal function, a privacy notice at a form, or a consent control that changes which tags load.
4. The open questions that affect publication, including unverified practices, unresolved local rules, or a required local-language version.

The skills produce editorial and implementation guidance.
Approval of a draft depends on the operator's verified practices, the applicable national rules, and professional review where the decision is material or uncertain.

## Frequently asked questions

### Can I use the skills for a single country?

Yes.
Name the country and any relevant state, province, or territory.
The global skill works for a single market, and the three European skills offer focused entry points for European terms, privacy, and cookies.

### How do the skills handle a worldwide website?

List the markets the business serves or plans to launch in first.
The global skill checks the relevant establishment, audience, and activities and records which markets it could verify.
The [European jurisdiction guide](JURISDICTIONS.md) and [official market sources](skills/global-web-policies/references/market-sources.md) provide starting points for checking national rules.

### Can I use a template without installing a skill?

Yes.
Open the relevant template and fill only the sections that apply to your site.
Use the linked reference material to verify local requirements and tie each claim to the real website or product flow.

### What should I prepare for a cookie policy review?

Provide the relevant page types, a list of tags and providers, and redacted evidence of what loads on first visit and after each available choice.
Include hosted checkout, logged-in pages, or embedded widgets when they use different tools or domains.

### How are contract documents such as a DPA handled?

The SaaS profiles flag when a separate data processing agreement may be needed.
The [privacy policy template](skills/eu-privacy-notice/assets/privacy-template.md) focuses on explaining processing to the people whose data is involved.

## Maintain the references

When changing a legal rule, link to the official consolidated text, decision, or current regulator guidance and record its applicability date.
Check national transposition and, where relevant, EEA incorporation and territorial extent.
Keep examples fictional and keep private project evidence outside this repository.
Each skill bundles its references and templates so a standalone installation has everything it needs.
The shared copies include `policy-tells.md` and `model-policies.md` from the global skill, `jurisdictions.md` from [JURISDICTIONS.md](JURISDICTIONS.md), and the global skill's `eu-*-legal-basis.md` from each European skill's `legal-basis.md`.
Edit the source file and copy it unchanged to each copy listed in [`scripts/validate.py`](scripts/validate.py).
Run `python scripts/validate.py` before opening a pull request to check skill metadata, identical copies, links to the repository from inside a skill, and relative links.
When changing a skill, stage any new skill files and regenerate the downloadable ZIPs with `python scripts/package_skills.py`.
When releasing a new version, add an entry to the [changelog](CHANGELOG.md), then update the version in the plugin manifest and the download section before generating the ZIPs.
Run `python scripts/package_skills.py --check` to verify that the ZIPs match the source folders and the manifest version.

Open an issue or pull request for a source correction, a new market reference, or an example that reveals a gap in a template.
Include the jurisdiction, the official source, and a short explanation of what changes for the reader.
