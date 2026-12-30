# Decision gates: investigation and challenge checklist

Use the relevant sections in full and justify N/A items. Prioritize potentially fatal assumptions. Do not treat this checklist itself as evidence.

## Gate 1: Business and financial viability

### Problem and market
- Define user, buyer, geography, segment, frequency, severity, unmet need, budget and existing workflow. Ask for documented interviews, retention, paid pilots or other behavioral evidence; do not invent it.
- Research direct market leaders, indirect competitors and status quo. Seek at least 3 relevant alternatives where available; explain selection, market/region, date, competitor size or traction indicator and source, pricing, acquisition, positioning, core features, customer complaints and limitations. Do not call an app a market leader without credible evidence; distinguish estimates and self-reported figures. If market is niche, explain the smaller sample.
- Compare established successes and failures; include reasons incumbents could replicate the idea, why buyers switch, switching cost, defensibility, and distribution bottlenecks. No competitor is not evidence of demand. Feature parity is not differentiation.
- Estimate market opportunity bottom-up (reachable customers × adoption × realistic annual net revenue per customer) with dated sources and ranges. Separate total, serviceable and realistically obtainable market; avoid market-share fantasy.
- Challenge demand and willingness to pay, with a falsifiable experiment (interviews about prior behavior, prototype test, paid pilot, or waitlist with clear limits). Free/portfolio/nonprofit goals may use value and sustainability metrics instead of revenue, but cost and funding still matter.

### Economics and operations
- Model base, downside and upside scenarios, with assumptions and currency/time period. Revenue from paying customers × net price (deduct discounts, commissions, refunds where applicable), cost per active/paying customer, gross and contribution margins, fixed costs, initial development cost, taxes where applicable, CAC by channel, churn/retention, payback, runway and break-even.
- Contribution per customer = net revenue per customer minus variable serving/support/payment costs. Break-even paying customers = fixed costs / positive per-customer contribution (same time period). If non-positive, no finite break-even under these assumptions. CAC payback = CAC / positive monthly contribution; use LTV only if retention assumptions are credible and state model limits. Cash runway = liquid budget / positive monthly net burn; if burn fluctuates use monthly cash flow.
- Consider AI/API usage, infrastructure, support, moderation, security, store/payment commissions, tax, compliance costs, maintenance, third-party vendor dependency, staffing, time to launch and working capital. Never use gross revenue as profit; do not double count fees; distinguish fixed vs variable, revenue vs cash flow and recurring vs one-time costs.
- Stress test acquisition +100%, revenue/adoption or price -50%, churn up, costs up, delays and near-zero revenue. Choose scenario inputs appropriate to the domain, not fixed universal thresholds. Check whether the founder can survive downside and how funding is secured.
- Reviewer: independently recompute unit economics and sample scenarios; ask what has to be true for a profitable business, identify at least one serious contrary hypothesis and evidence to test it.

## Gate 2: Legal, government and regulatory feasibility

- Identify launch jurisdictions, operating entity, users (children, consumers, businesses), types of data, controller/processor roles, flows, storage/retention, cross-border transfer, permissions and product claims. Avoid presuming the same law everywhere.
- Check data protection, collection minimization, lawful basis/consent and withdrawal, disclosure, rights/deletion, security, breach obligations and sensitive data (location, biometric, health, children's, financial information). Note applicability and any exceptions or uncertainty.
- Examine sector requirements where relevant: financial/investment/payments/licensing, healthcare, education, employment, gambling, advertising, consumer protection/refunds, online safety/UGC moderation, children, accessibility, tax/company obligations, import/export or sanctions, local hosting/data residency.
- Check intellectual property rights, trademarks, data/content licensing, terms of service, third-party APIs, open-source license compatibility, AI training/data and content rights. Do not assert ownership or freedom to operate without evidence.
- Use primary law, regulator guidance, official government and licensing registers. Record jurisdiction, authority, applicable provision, effective date, why it applies, exact operational implication and whether independent counsel or regulator authorization is necessary. Flag legal interpretation versus clear text. Not legal advice; do not claim clearance.
- Reviewer: challenge legal applicability, jurisdiction, exceptions, actual user/data flow, source hierarchy and source currency. Require a lawful compliant path or HOLD/PIVOT/FAIL. A disclaimer alone does not replace legal obligations. Do not design evasion.

## Gate 3: Platform rules and technical/distribution feasibility

Start from intended distribution: App Store, Google Play, private enterprise, web/PWA, API marketplace/self-hosted or other. For each **essential** and high-risk feature construct a matrix with feature, user need, platform/channel/region/version, official policy and section, technical API availability, permission/entitlement requirements, declarations/disclosures/consent, policy assessment (permitted/conditional/prohibited/unknown), proposed alternative, and impact on value proposition.

### Official policy starting points

These navigation links are starting points only: reopen the current authoritative documents and any applicable regional terms at the time of each validation. Capture the actual sections, dates, and rule text relevant to the feature.
- [Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- [Google Play Developer Program Policy](https://support.google.com/googleplay/android-developer/answer/18977446)
- [Android Developers permission documentation](https://developer.android.com/training/permissions/requesting)
- [Android Developers background location documentation](https://developer.android.com/develop/sensors-and-location/location/background)

### iOS / Apple platforms
- Consult current Apple App Store Review Guidelines, relevant Apple Developer documentation/API/entitlements, privacy disclosures/manifests, and applicable regional distribution/payment terms.
- Check permissions and background execution/location, data use/tracking/ATT, account deletion, sign-in, in-app purchases/subscriptions/payment options, user-generated content/moderation, sensitive data and restricted APIs. Examine platform-specific rules and minimum OS requirements. Verify business justification and disclosure, not just technical permission.

### Android / Google Play
- Consult current Google Play Developer Program Policies, policy help and Android Developers docs for the target SDK/OS, distribution and region.
- Check restricted permissions (including background location if relevant), foreground service and background execution rules, prominent disclosures/consent, data safety, account deletion, billing, user-generated content, ads, device/data abuse, sensitive/restricted APIs and required declarations. An Android API being available does not mean Google Play permits the intended use.

### Web / API / other
- Check browser/device APIs, HTTPS, permissions and background limitations, compatibility, standards and distribution/host/provider requirements (e.g. payment provider, app marketplace, identity provider, API rate limits, authentication and commercial use terms). For APIs consider data provenance, access scope, abuse controls, security, availability and contract terms. Evaluate applicable web standards using official specs/docs. Do not conflate a technical limitation with government law.
- For other platforms or channels use the analogous current vendor and distribution documentation; avoid assuming identical rules.

### Feature-specific blocker example (illustrative, not a fixed rule)
A location-based social question/answer idea requests continuous background location solely to activate posting. Research current official Apple and Google rules, determine if that purpose qualifies, examine declaration/approval requirements, user expectations, consent and data handling under applicable law. Do not assert all background location is forbidden. If background permission is not justified or allowable, consider user-initiated foreground location, manually selected region or coarse location, then reassess business value, law and platform policies. If the value proposition truly requires a prohibited use, FAIL that gate. If applicability or approval is unresolved, HOLD. Never promise store approval.

Reviewer: verify every essential feature against current official policy, exact requirement versus interpretation and region/version; explicitly test whether the suggested workaround remains lawful, allowed and technically feasible. Approval on one platform cannot clear another. A technically implementable feature can still be prohibited by distribution policy.

## Cross-gate pre-mortem

Assume this idea has failed six months after launch. Identify the strongest plausible business, financial, legal and platform causes and their earliest observable signals. Rank by severity and likelihood with justification (not invented precision); define evidence required to reduce each risk. Re-evaluate other gates when a pivot changes product economics, users, region, data or distribution. 
