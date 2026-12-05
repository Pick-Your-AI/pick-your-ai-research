# Data outreach drafts

Emails asking data owners for permission, API access or price feeds, so that the Pick Your AI builder can show their data with a source and a date. They were researched and drafted on 2026-12-03 and refreshed on 2026-12-04 (background: internal-discussion #19 "Data schema and database", members only). They are signed by Lars van der Zande and go out from **lars@pickyour.ai**.

## Before sending

1. **Keep the wording about our status:** "a volunteer project; we are setting it up as a non-profit", and say plainly that Pick Your AI is a free, non-commercial tool for now (drafts 01–15 do). Never write "registered non-profit". Our legal status is not yet verified, so don't call us a registered non-profit or charity.
2. **Check the contact route** in the comment at the top of each file. Some vendors only take a contact form or a support ticket (see the "To" column). In that case paste the body into the form.
3. **Silicon Mechanics** now redirects to Thinkmate. Draft 06 names both companies and is the only one sent; 07 is merged into it, don't send it.
4. **Don't promise anything the drafts don't promise.** That covers affiliate deals, payments, logos and launch dates. The drafts offer only attribution, a link back, and a short demo call.

5. **Facts about our data must match the builder's `docs/DATA_SOURCES.md`** (voice builder repo): for example United Compute supplies 671 offers from 48 clouds (CC BY 4.0); Watt & Rack and Coloprice are used with credit (CC BY 4.0). Recheck before sending if the snapshot changes.

## Machine-readable manifest

[send-manifest.json](send-manifest.json) has one entry per draft: file, channel (`email`, `contact-form`, `github-issue`, `support-ticket`), `to` (an address only for email), subject, order, earliest send day and status. In every draft file the subject is the `Subject:` line and the body is all text after it (from "Hi ..." to the signature); the `To:` line and the HTML comments are not part of the body. Earliest send days follow the plan below, with day 1 = 2026-12-05.

## Sending plan: slowly, one at a time

The domain is new, and a burst of cold emails from a new address can get it flagged as spam and hurt every later email from `@pickyour.ai`. So:

1. **Mail authentication first.** As of 2026-12-05, `pickyour.ai` has an SPF record (`v=spf1 mx ip4:64.68.190.0/24 ~all`) and DMARC at `p=quarantine`, but **no DKIM key was found on the common selector names.** With DMARC set to quarantine, mail that fails DKIM or SPF alignment can land in spam. Enable DKIM in the host's email panel before any bulk sending, and until it is on send only the first warm contacts (United Compute 15, Coloprice 14, Watt & Rack 13; manifest orders 1–3). Then send a test to a Gmail and an Outlook address and check that the headers say `spf=pass` and `dkim=pass` before the rest.
2. **Start with the warm contacts.** Send first to those who publish data under CC BY and gain from attribution: United Compute (15), Coloprice (14) and Watt & Rack (13). Then send to the API programmes: Geizhals (01) and eBay (02, a support ticket, not an email).
   Permission requests come after the mail authentication step above, one per day at most and after the CC BY contacts: LocalScore (19), then BuildCores (18, a GitHub issue), then OpenRouter (16) and Artificial Analysis (17), then the unlicensed repo issues (20, one repo at a time). Until each of 16 and 17 is answered in writing, don't use that data; for 19 and 20 keep using it only for private calibration.
3. **Then send to the system builders at 2–3 a day,** each written to that one company. Never BCC, never mail-merge, and never send the same text to several companies on the same day. Prefer contact forms where the vendor offers them.
4. **Plain text,** with no tracking pixels, link shorteners or attachments. Use one link: the GitHub org.
5. **Wait before following up.** Send at most one follow-up, after 10 working days (for 00 TechPowerUp, sent 2026-12-03: earliest 2026-12-17, from `lars@pickyour.ai`). Stop if someone says no.

## After sending

- Change the file's `Status` comment to `sent YYYY-MM-DD by <name>` and update the table below.
- Post one line on internal-discussion #19 per email sent: who it went to and what was asked.
- Record replies on #19 (licence terms, prices, conditions). Agreements and licence texts go in this folder as `NN-vendor-reply.md`, so the data team can check what we are allowed to show.

## Drafts

| File | Recipient | To | Ask | Status |
|---|---|---|---|---|
| [00-techpowerup.md](00-techpowerup.md) | TechPowerUp | w1zzard@techpowerup.com | Licence for the GPU/CPU spec database: price, fields, update cadence | **Sent** 2026-12-03 by Lars from his personal address. Record only; send follow-ups from `lars@pickyour.ai` |
| [01-geizhals.md](01-geizhals.md) | Geizhals | bd@geizhals.at | API access for EU GPU and component prices | Ready |
| [02-ebay.md](02-ebay.md) | eBay Developers Program | Support ticket (see file) | Marketplace Insights API access, plus written consent for a public price-comparison tool | Ready |
| [03-puget.md](03-puget.md) | Puget Systems | Contact form (see file) | Permission to show configured-system prices with attribution, or a price list/feed; update cadence | Ready |
| [04-bizon.md](04-bizon.md) | Bizon | sales@bizon-tech.com | Same as Puget | Ready |
| [05-exxact.md](05-exxact.md) | Exxact | sales@exxactcorp.com | Same as Puget | Ready |
| [06-thinkmate.md](06-thinkmate.md) | Thinkmate | tmsales@thinkmate.com | Same as Puget | Ready |
| [07-silicon-mechanics.md](07-silicon-mechanics.md) | Silicon Mechanics (now part of Thinkmate) | tmsales@thinkmate.com | Same as Puget; merge with 06 | Merged into 06. Do not send |
| [08-lambda.md](08-lambda.md) | Lambda | Contact form (see file) | Same as Puget | Ready |
| [09-broadberry.md](09-broadberry.md) | Broadberry | sales@broadberry.co.uk | Same as Puget | Ready |
| [10-supermicro.md](10-supermicro.md) | Supermicro eStore | Contact form (see file) | Same as Puget | Ready |
| [11-it-creations.md](11-it-creations.md) | IT Creations | sales@itcreations.com | Same as Puget | Ready |
| [12-servermonkey.md](12-servermonkey.md) | ServerMonkey | Contact form (see file) | Same as Puget | Ready |
| [13-watt-and-rack.md](13-watt-and-rack.md) | Watt & Rack | Contact form (see file) | Thanks for the CC BY colocation data; confirm the attribution format; update cadence | Ready |
| [14-coloprice.md](14-coloprice.md) | Coloprice | hello@coloprice.com | Same as Watt & Rack | Ready |
| [15-unitedcompute.md](15-unitedcompute.md) | United Compute | max@unitedcompute.ai | Thanks; confirm attribution; ask whether Vast.ai-derived rows may be redistributed under CC BY; possible higher volume later | **Sent** 2026-12-05 from `lars@pickyour.ai`; follow up no earlier than 2026-12-18 |
| [16-openrouter.md](16-openrouter.md) | OpenRouter | support@openrouter.ai | Permission (Terms §12) to show endpoint prices, quantization and data-retention flags from the public API, with attribution | Ready. Do not use the data before a reply |
| [17-artificial-analysis.md](17-artificial-analysis.md) | Artificial Analysis | hello@artificialanalysis.ai | Written consent under Data Platform Terms §5c for a non-commercial model-selection tool | Ready. Do not use the data before a reply |
| [18-buildcores.md](18-buildcores.md) | BuildCores OpenDB | GitHub issue (see file) | Using OpenDB under CC BY-NC-SA for now; how to ask for a future commercial or attribution grant; offer corrections for 0-as-unknown fields | Ready |
| [19-localscore.md](19-localscore.md) | LocalScore (Mozilla Builders) | contact@localscore.ai | Display rights for results, with attribution | Ready |
| [20-unlicensed-benchmark-repos.md](20-unlicensed-benchmark-repos.md) | Unlicensed benchmark repo owners (kyuz0, BAEM1N, alesha-pro, bluepaun, oMLX, llamabench.ai, KTransformers board) | GitHub issue per repo (see file) | Add a licence (CC BY or CC0) or give permission to show results | Ready |

Each file's contact address or form was checked on 2026-12-03, and its source is cited at the top of the file.
