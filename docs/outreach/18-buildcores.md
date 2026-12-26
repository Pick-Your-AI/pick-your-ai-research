<!-- Contact source: BuildCores OpenDB licensing page, https://github.com/buildcores/buildcores-open-db/blob/main/docs/licensing/README.md (checked 2026-12-04): commercial or other requests go in a GitHub issue at https://github.com/buildcores/buildcores-open-db/issues/new. Write this as the issue text and keep it free of confidential details, as that page asks. No e-mail address is published. -->
<!-- Status: ready to post from the Pick-Your-AI GitHub account or Lars's account. -->

To: GitHub issue: buildcores/buildcores-open-db
Subject: Licensing question: using OpenDB in a free non-commercial tool, and a future attribution grant

Hi BuildCores team,

I volunteer on Pick Your AI (https://github.com/Pick-Your-AI), an open, static website that helps people work out what hardware they need to run AI models locally and what it costs. We are setting it up as a non-profit. One part is a voice-guided build planner, and every number it shows carries its source and the date it was checked.

Thank you for OpenDB. We use it for GPU and component specifications under CC BY-NC-SA 4.0, for now and only because the project is non-commercial. Concretely: we credit "BuildCores OpenDB" with a link, keep the licence notice, say what we changed, and keep OpenDB-derived data in its own dataset file under CC BY-NC-SA 4.0, separate from our other data.

Two questions:
1. If the project ever becomes commercial, or if you would like a different attribution format today, how should we ask for a licence? We would start a new inquiry as your licensing page describes; we are not asking for one now.
2. May we contribute corrections back? While matching OpenDB against other spec sources we noticed a few fields where 0 seems to mean "unknown", for example `memory_bus: 0` on the RX 570, which has a 256-bit bus. We would be glad to send a PR with sourced fixes for these, following your CONTRIBUTING guide, if that is useful.

We will not use anything beyond the CC BY-NC-SA terms without your written agreement.

Happy to do a short call and show you a demo of the builder, whatever suits you.

Thanks,
Lars van der Zande
Pick Your AI (volunteer project; we are setting it up as a non-profit)
lars@pickyour.ai
https://github.com/Pick-Your-AI
