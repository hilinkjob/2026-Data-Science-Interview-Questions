# Daily Data Science Interview Questions by Linkjob.ai

**This interview-question repository tracks recently reported Data Science and Analytics interview questions at major North American tech companies.**

✔️ While this repository includes only a fraction of available interview questions, we invite you to explore the comprehensive guides at [https://www.linkjob.ai/interview-questions/](https://www.linkjob.ai/interview-questions/). Linkjob AI is an AI interview assistant that helps you get through interviews more smoothly.

---

<div align="center">
<p>
    <a href="https://www.linkjob.ai/?utm_source=github&utm_medium=repo&utm_campaign=data">
        <img src="./static/img/linkjob-cta.svg" alt="Try Linkjob.ai — Real-Time AI Interview Assistant" width="600">
    </a>
</p>

---
<h4>
Only interview questions added in the last <span style="color: red; font-weight: bold; font-size: larger;">7</span> days are listed due to capacity constraints.
<br>
For a complete list, click the following link below:
</h4>
<a href="https://www.linkjob.ai/interview-questions/?utm_source=github&utm_medium=full_list&utm_campaign=data">
    <img src="./static/img/full-guides-cta.svg" alt="Complete list of interview guides on Linkjob.ai" width="560">
</a>
</div>

---
## Daily Interview Question List

The table lists the company, role/track, interview round, a concise summary of the question, a related Linkjob AI guide (when one exists), and a link to real-time AI interview assistance.

<!-- TABLE_START -->
<p align="center"><sub>Last updated: <b>Dec 22, 2026</b> · 11 questions shown from the last 7 days</sub></p>

| Company | Role / Track | Round | Question | Related Guide | Real-Time AI Help | Date Added |
| --- | --- | --- | --- | --- | --- | --- |
| **Kikoff** | Data Scientist | Technical Screen | SQL, pandas, and an email campaign case: SQL with LAG, LEAD, and window functions, where a request for the top 3 must include ties. Pandas with GROUPBY and JOIN to calculate metrics such as CTR by dimension, starting by describing the tables and noticing that an impression column stored as object contained nonnumeric characters. Case: an email campaign run in two regions showed positive lift overall, but one region was negative and the other positive; discuss Simpson's paradox, whether you would agree if marketing wanted to launch it in all markets and why, and why randomization might give different regional sample distributions in each experimental group. Statistics: explain p-value and power, and for a given sample size find the expectation and variance when one out of every five people clicks versus when each person has a 20% probability of clicking. | — | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=data) | Dec 22 |
| **Meta** | Senior Data Engineer (IC6) | Phone Screen | Online grocery app phone screen: given rows of item, department, and price, find the department with the highest average price and return that department with its average. Follow-ups: design a leadership dashboard and choose its metrics, show on the dashboard whether a launched feature was a success, write out the tables and columns for the data model, and design the pipeline from raw data ingestion to serving. SQL: with purchases, products, departments, and stores, a popular product is one whose revenue today is at least twice its historical average daily revenue excluding today; return the names of the top five departments in descending order of how many popular products they have today. | — | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=data) | Dec 21 |
| **Harvey** | Data Scientist | Product / Metrics Case | An AI memory feature has been created: how do you measure its effectiveness? Follow-ups: memory creation goes up 20% but memory per user has not gone up, how would you investigate; the thumbs-up rate for responses has gone up but memory use is flat, what is your hypothesis; and the PM wants to use memory used as the success metric, how would you argue your position? | — | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=data) | Dec 20 |
| **PlayStation** | Data Scientist | Experiment Design | A homepage banner is meant to increase sales or run a promotion, and the product team decides to use ARPU to measure success: how would you set up the experiment? Follow-ups: how to calculate ARPU, secondary and guardrail metrics, whether to launch if the primary metric and guardrails move in different directions, which statistical test to use for ARPU vs. a percentage metric when ARPU is skewed by heavy spenders, and how to explain an overall negative ARPU that shows positive lift in every individual region. | — | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=data) | Dec 20 |
| **Meta** | Data Engineer | SQL | Given signups(user_id, signup_ts) and events(user_id, event_ts, event_name), calculate Day 7 retention by UTC signup date (counting users who opened the app exactly 7 calendar days after signup and excluding incomplete cohorts); follow-ups cover retaining users with no events (LEFT JOIN) and deduplicating multiple opens on Day 7. | — | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=data) | Dec 19 |
| **Amazon** | Data Scientist | ML & NLP Fundamentals | Rapid-fire ML and NLP fundamentals: compare collaborative filtering vs. content-based filtering, intuitively explain the mathematical formulation of GRPO (Group Relative Policy Optimization), and defend modeling choices from past research projects. | — | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=data) | Dec 19 |
| **Apple** | Data Scientist | Case Study & Coding | Build and implement a time-series forecast for supply and demand planning: walk through data exploration, method selection, and demand-variation drivers, present the reasoning to a business audience, and code the approach; follow-ups probe past project data pipelines, preprocessing, and model monitoring. | — | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=data) | Dec 18 |
| **Meta** | Data Scientist | SQL / Analytics (AI-assisted) | Fraud analysis across three tables (platform reports, model data, experiment logs): find the platform where reports declined (April much lower than January) and analyze why; two tables share no join key, so assumptions must be discussed with the interviewer. | — | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=data) | Dec 17 |
| **Uber** | Senior Data Scientist | Product / Metrics Case | Evaluate the business impact of a lower ETA. Follow-up: how would you evaluate it if you cannot run a switchback experiment? | [📖 Guide](https://www.linkjob.ai/interview-questions/uber-coding-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=data) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=data) | Dec 17 |
| **Uber** | Senior Data Scientist | Product / Metrics Case | Design a system (metrics + intervention) to help drivers or riders when the actual ETA turns out greater than the expected ETA. | [📖 Guide](https://www.linkjob.ai/interview-questions/uber-coding-interview/?utm_source=github&utm_medium=blog_link&utm_campaign=data) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=data) | Dec 16 |
| **Airbnb** | Senior Data Scientist | Product Case | Two case scenarios, improving search and holding conferences in certain cities; for each, define how you would measure business impact. | [📖 Guide](https://www.linkjob.ai/interview-questions/airbnb-hackerrank-questions/?utm_source=github&utm_medium=blog_link&utm_campaign=data) | [Real-Time AI Interview Assistant by Linkjob.ai](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=data) | Dec 16 |
<!-- TABLE_END -->
