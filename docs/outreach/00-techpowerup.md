<!-- Contact source: https://www.techpowerup.com/database-licensing/ (checked 2026-12-03). -->
<!-- Status: sent 2026-12-03 by Lars from his personal address. Record only; do not resend. Send follow-ups from lars@pickyour.ai. -->
<!-- Follow-up: one only, after 10 working days from 2026-12-03 (earliest 2026-12-17), from lars@pickyour.ai. Stop if they say no. -->

To: w1zzard@techpowerup.com
From: (Lars's personal address)
Subject: Licensing the GPU/CPU database for Pick Your AI (a volunteer "PCPartPicker for AI")

Hi W1zzard,

I'm Lars, one of the volunteers behind Pick Your AI (https://github.com/Pick-Your-AI). We're a small group of AI enthusiasts building something like PCPartPicker, but for AI. You tell it which model you want to run and how you'll use it, and it helps you pick a setup that runs it well: a GPU, a full PC or server, or a hosted option. We're doing it as a community project and setting it up as a non-profit.

Running a model well depends on details your database has better than anyone: VRAM size and type, memory bus and bandwidth, PCIe generation and lanes, power and card size, and on the CPU side cores, memory channels, supported memory speeds and PCIe lanes. We'd rather license that data properly than scrape it or copy it secondhand. I saw your database licensing page (https://www.techpowerup.com/database-licensing/), so I'm writing to ask:

1. What would a license cost for a non-profit, community project like ours, and what are the terms? We'd show the specs on a public website with attribution and a link back to TechPowerUp.
2. Does the licensed data include these fields? Today the free API leaves them out or withholds them for some products:
   - CPU PCIe lanes, maximum memory and memory channels, and AVX-512/AMX support
   - GPU NVLink / peer-to-peer support
   - Board-partner card sizes (length, slot width) and power connectors
   - Workstation and server parts (RTX PRO, H100/H200, MI300X, EPYC, Threadripper, Xeon, Ryzen AI Max)
3. How often is it updated, and is there a rate limit or a bulk export?

We'd love to set up a short call to show you what we're building. We have a working local demo that you can drive by voice or by clicking. It covers everything from someone choosing between a ChatGPT subscription and a home setup to sizing a multi-GPU server. Any time that suits you works for us.

Thanks for running such a useful resource; it's been the reference for years.

Best,
Lars van der Zande
Pick Your AI (volunteer project)
https://github.com/Pick-Your-AI
(personal address)
