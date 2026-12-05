<!-- Contact source: contact@localscore.ai: shown on https://www.localscore.ai (checked 2026-12-04). LocalScore is a Mozilla Builders project (site repo https://github.com/cjpais/LocalScore, CLI in https://github.com/mozilla-ai/llamafile/tree/main/localscore). -->
<!-- Status: ready to send from lars@pickyour.ai. -->

To: contact@localscore.ai
Subject: Display rights for LocalScore results

Hi LocalScore team,

I volunteer on Pick Your AI (https://github.com/Pick-Your-AI), an open, static website that helps people work out what hardware they need to run AI models locally and what it costs. We are setting it up as a non-profit. One part is a voice-guided build planner, and every number it shows carries its source and the date it was checked.

LocalScore is the broadest public set of local-AI results we have found. The weekly database export (blob.localscore.ai/db/localscore-latest.sqlite.gz) states no licence for the data itself, although the project code is Apache-2.0, so we want to ask before showing anything.

Could you confirm that we may display LocalScore results (accelerator, model, prompt and generation tokens per second, time to first token, and power where reported) in a free, non-commercial tool? Until you answer, we use them only for private calibration and do not show them.

If you agree, we would:
- credit "LocalScore (Mozilla Builders)" with a link to the result page, and show the date we checked;
- tell users that results come from a pinned llamafile runtime, so older numbers are not mistaken for current ones;
- fetch the export no more than weekly.

If you prefer a different attribution, or want us to use only part of the data, we will follow that.

Happy to do a short call and show you a demo of the builder, whatever suits you.

Thanks,
Lars van der Zande
Pick Your AI (volunteer project; we are setting it up as a non-profit)
lars@pickyour.ai
https://github.com/Pick-Your-AI
