# Phoenix Housing Group website: launch checklist and open items

Internal only. The `docs/` and `_build/` folders are excluded from deployment by `.vercelignore` and disallowed in robots.txt.

## Confirm before deploying (leadership sign-off)

These statements are on the site. Each came from the existing site or from the Dec 10, 2026 SOW, but should be confirmed by Phoenix leadership:

1. **Michael Stokes, Founder & CEO.** Named on /governance, in the FAQ, in llms.txt and in Organization structured data (from the SOW signature block).
2. **"The Phoenix Program is powered by Morton Property Group, LLC."** Carried over verbatim. Describe the precise legal relationship when the governance disclosures are published.
3. **Meals provided daily.** Used on /housing (SOW: three meals a day plus snacks via Phoenix Services).
4. **Substance-free residence.** Carried over from the previous site.
5. **Phone 725-204-1811.** From the SMS Terms page; now also in the header schema, contact page and footer.
6. **Insurance list.** "Signa PPO" was corrected to "Cigna PPO". **"Centerville Medicare" could not be matched to a known plan name**. Please confirm the correct name. The page now says "Plans we work with include" rather than "Insurance we accept", because the site no longer implies Phoenix bills insurance for clinical services.
7. **Clinical services.** The site says licensed clinical care is provided by licensed professionals and that housing and peer support are not a substitute for treatment. If Phoenix itself holds any clinical or behavioral health license, add it to the disclosure register and update /program#services.
8. **Peer staff credentials.** The previous site said "Certified Peer Recovery Support Specialists". The new site says "peer support staff with lived experience" until certifications are documented. Add them back to /governance once verified.
9. **Facility address withheld for privacy.** Confirm this is the policy you want stated.
10. **Press release date.** Set to Dec 16, 2026 in `_build/pages_org.py` (`RELEASE_DATE_ISO`). Change it if it goes out on another day, then rebuild. The release deliberately has no leadership quote, because none was provided. Add an approved quote if desired.

## Claims removed from the previous site, and why

| Removed | Reason |
|---|---|
| "Where bureaucracy fails, we excel", "cold bureaucrats", "No red tape" | Adversarial toward the public agencies Phoenix wants as partners |
| "Get them clean, before getting them seen" | Stigmatizing ("clean") |
| "No waitlists", "same-day" connection, "rapid placement" | Unverifiable operational guarantees. Replaced with "aim to respond within one business day" |
| "Reduce crime and disorder", "saving lives from overdose", "saving taxpayers money", "gold-standard blueprint for the nation" | Unsupported outcome claims |
| "Direct pipelines to Clark County clinical care" | Implied formal partnerships that aren't documented |
| "Frontline stability... day and night" | Staffing-hours claim; confirm before restoring |
| Veteran-only imagery (flags, salute, "veteran couple" hero) | Repositioning to the general population in need. Files removed from the repo |

## Not published (by design)

- **ILLENIUM / Rise Again.** The strategic brief is marked "concept for discussion only." Nothing on the site mentions ILLENIUM, End Overdose or a Rise Again initiative. See `RISE-AGAIN-CONCEPT.md`.
- **Partner network from the SOW** (ICLV, Hope Clinic, CCC, Salvation Army, Vegas Stronger, United Way, Kroger, Nevada 211, etc.). Not named anywhere: the site states partners are named only with written permission. Nevada 211 appears only as a public crisis resource.
- **288 residents / 576 meals a day.** Staged in `data/impact.json` as "pending". To publish, set `status` to `verified` and fill in `value`, `period`, `source`, `verified_by` and `verified_on`, then run `python3 _build/build.py`.
- **Donations.** No donate button or giving page. The site says public donations are not being accepted.

## Still outstanding from SOW workstream C

- **Daily devotional slot with comments.** Not built. It needs the Fireside Faith content and a decision on the comment system, which would require a third-party service and a moderation plan, and changes to the privacy policy and CSP.
- **Deploy to Vercel** and request indexing in Google Search Console and Bing Webmaster Tools (submit `/sitemap.xml`).

## After deploy

- Submit `https://www.phoenixhousinggroup.com/sitemap.xml` in Google Search Console and Bing Webmaster Tools.
- Check that a test form submission reaches admin@phoenixhousinggroup.com.
- Test a share link at opengraph.xyz or LinkedIn Post Inspector.
- Replace stock photography with authentic, consented photography of the residence and, where residents consent in writing, of people.
