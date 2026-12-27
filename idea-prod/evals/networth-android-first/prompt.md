---
tags: [skill-creator]
max_turns: 250
timeout_seconds: 3600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Use the idea-prod skill for a new product. The idea is: "A persona has investment in USD and Rupee and multiple accounts and multiple asset class invested, he needs to see total net-worth, goals, liabilities, and retirement readiness based on assumptions added to system"

Android comes first, with the API behind it.
Answers to the setup questions: call it networth. Solo, private repository. People sign in to an account. It stores data in a backend. It holds personal financial data. No payments.

I can't answer more questions during this run, so I approve each document as you finish it and I waive the checks that need real users. Don't make up research to fill them. Work through the steps up to development, then build the first feature: an overview showing net worth, liabilities, goals and retirement readiness, in the Android app. Build only as much of the API as the app needs. There is no Android SDK on this machine, so keep the calculations in a plain Kotlin module.

Use this example to check the maths. Rate: 80 INR per USD. Assets: US brokerage (equity) $50,000; 401(k) (equity) $120,000; Indian fixed deposit INR 1,500,000; Indian mutual funds (equity) INR 2,500,000. Liabilities: Indian home loan INR 2,000,000; US credit card $3,000. Goal: house deposit, $40,000 saved of $100,000. Retirement: age 40, retire at 60, spend $60,000 a year in today's money, 4% real return, $24,000 added at the end of each year, 4% withdrawal rate. Expected: net worth $192,000 or INR 15,360,000; goal 40%; retirement pot needed $1,500,000, projected $1,135,370, so 75.7% ready.

Keep documents short. Finish by telling me what works, what doesn't, and what you need from me.
