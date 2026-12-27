# Hieu Nguyen

Product leader · AI products, platforms & new ventures

I’m a product manager pursuing my MBA at Berkeley Haas. Before Haas, I built AI banking and investment products at Cake, lending platforms at Fundiin, and enterprise payments at ZaloPay. I connect customer research and business strategy with technical product design—from launching new revenue streams to scaling core platforms and putting AI and ML into use.

I build small tools to work through problems I know firsthand—keeping in touch with people, making notes useful, and understanding customer feedback. My GitHub has the working code, experiments, and decisions behind them.

## Professional background

### Cake by VPBank

Senior Technical Product Manager | 2025–2026

Built Cake’s first customer-facing AI roadmap and scaled AI-assisted payments to 500K transactions. Expanded investment products to 6K+ new accounts in one month and launched a travel mini-app platform, alongside risk controls serving 1M MAUs.

### Fundiin

Principal Product Manager (2024–2025); Senior Product Manager (2023–2024) | 2023–2025

Grew monthly funding capacity 10×, launched QR Pay-Later to triple MAUs, and overhauled the lending core for 4× revenue volume. Led ML underwriting product design, credit-bureau integration, self-service analytics, and PM development.

### ZaloPay · VNG

Product Manager (2022–2023); Associate Product Manager (2021–2022) | 2021–2023

Launched cross-border remittance in six months with a 30+ member team. Defined enterprise payment APIs that grew transaction and payout volume, and improved conversion 20% across 15+ partners through analytics, 30+ interviews, and experiments.

## Education

### University of California, Berkeley, Haas School of Business

Master of Business Administration | May 2028

A global perspective on AI-native products, business models, and scaling across markets. Building research and decision tools alongside the MBA.

### National Economics University, Hanoi

Bachelor, Marketing Management | June 2021

Marketing taught me to connect customer needs with product and business decisions. I apply that foundation to product design, pricing, quality, distribution, promotion, and monetization.

### Fulbright University Vietnam

Co-Design Year · gap year | 2018

During a gap year, I joined 54 co-design students helping shape Vietnam’s first liberal arts university. Learning across disciplines and welcoming students and families taught me to listen across perspectives and build with the people a system serves.

[My reflection on the co-design year](https://fulbright.edu.vn/nguyen-trung-hieu-on-fulbrights-community) · [University](https://fulbright.edu.vn/)

## Independent projects

### Afield

Turns chosen sources into cited briefs and on-demand audio for reading or listening.

My reading was scattered across newsletters, email, blogs, and news sites. Saving more links did not make it easier to connect the ideas or keep up with a topic. A roughly 45-minute trip across the Bay created another opportunity: I could listen when reading a screen was impractical. I wanted the experience to fit my interests and available time, rather than another feed to scroll.

I designed two connected journeys. Explore answers a specific question; Stay Updated follows a topic over time. AI suggests subtopics and recurring learning sources, while the reader chooses what to follow. The reader can set depth, source coverage, reusable briefing blocks, and a reading or listening budget. The output is a saved, cited text brief with audio available on demand. The current source layer reads public pages and feeds.

Stack: Next.js, TypeScript, Gemini, Tavily, Supabase.

Status: Personal proof of concept. The repository includes the implementation, product decisions, and walkthroughs using synthetic data. Live deployment is on the way.

[Full case study](projects/afield.html) · [Repository](https://github.com/hieu-nguyen-nth/afield)

### Spotify Insight Pipeline

Turns 244,582 customer reviews into product priorities linked to the original evidence.

A large review dataset can produce an impressive chart without a trustworthy product recommendation. Topic labels are judgments, review volume is not the same as harm, and a priority score can hide uncertainty. I wanted to connect raw feedback to a recommendation that a reader could inspect, challenge, and trace back to the original reviews.

I used a Codex-assisted workflow to define and review the pipeline, Jev for bounded language-classification tasks, Python and SQL for data preparation and arithmetic, and local Qwen for issue names and recommendation drafts. The run ingested 660,622 source rows and completed classification for 244,582 original reviews. The dashboard publishes saved findings and selected evidence; visiting it does not trigger another model call.

Stack: Python, SQL, Jev, Qwen, Supabase.

Status: Completed analysis subset. The dashboard and repository expose saved results, evaluation reports, and a decision memo. Findings describe the completed subset; they are not population estimates.

[Full case study](projects/spotify-insight-pipeline.html) · [Repository](https://github.com/hieu-nguyen-nth/spotify-insight-pipeline)

### Personal Recruiting System

Coordinates job discovery, company research, and application drafts with Codex skills and Notion.

Job discovery, company research, relationship notes, and resume preparation often become separate activities. Two roles at one company can lead to duplicate research; a new chat can lose the last decision; a polished draft can drift beyond the candidate’s actual experience. The product problem was continuity and evidence, not the absence of another application.

I designed a coordinator that routes work through reusable methods for evaluation, company research, networking, tailoring, and QA. Notion holds durable Jobs, Companies, People, and Events records. Candidate evidence stays in private source files. The public repository is a reference implementation with a fully fictional worked case, allowing readers to inspect the method without exposing personal recruiting records.

Stack: Codex, Reusable skills, Notion, MCP.

Status: Reference implementation. The public repository contains a fictional demonstration, schemas, methods, and design decisions. It does not contain private candidate records or establish a live automated installation.

[Full case study](projects/personal-recruiting-system.html) · [Repository](https://github.com/hieu-nguyen-nth/personal-recruiting-system)

### Local Knowledge Wiki

Builds a searchable Obsidian wiki and answers questions with local Gemma, retrieval, and source citations.

Status: Local prototype · runs offline after setup.

[Code and approach](https://github.com/hieu-nguyen-nth/personal-wiki-local-gemma-rag)

## Selected professional stories

### Cake by VPBank — Set the direction for Cake’s first customer-facing AI features

Challenge: Cake needed a concrete direction for customer-facing AI: which banking tasks to simplify, which ideas to prototype, and what to prioritize before committing to delivery.

My contribution: I used competitor benchmarking to identify and prioritize three features around simpler customer journeys. I worked with Data Science to make the concepts tangible through prototypes and brought the roadmap to leadership for approval.

Result: Leadership approved the roadmap for three customer-facing AI features, supported by competitor benchmarking and prototypes developed with Data Science.

- Benchmarked the opportunity: Compared competitor approaches to customer-facing AI and used that work to identify opportunities to simplify banking tasks.
- Prioritized three features: Turned the opportunity set into a focused roadmap, connecting the proposed features to the customer experience they should improve.
- Prototyped with Data Science: Partnered with Data Science to explore the proposed capabilities and support the leadership review with prototypes.

[Full decision story](stories/cake-ai.html)

### Cake by VPBank — Let Risk deploy controls in hours across product lines

Challenge: Risk controls were spread across product teams. A policy change depended on engineering work and release schedules, making it difficult for Risk to respond quickly across product lines.

My contribution: I designed a real-time risk engine with the Risk team, translating operational workflows and data models into configurable controls they could operate across products.

Result: Fraud-control deployment fell from days to hours. The configurable tools served product lines with 1M monthly active users.

- Mapped the operating workflow: Reviewed existing engines and Risk workflows to identify where policy changes became engineering requests and release dependencies.
- Made policies configurable: Translated policy logic and required data into tools for configuring rules, rather than treating every change as a separate product release.
- Aligned delivery across products: Prototyped the admin experience and coordinated backend, mobile, web, card, and operations teams around the shared engine.

[Full decision story](stories/cake-risk.html)

### Cake by VPBank — Expand investment products around a multi-asset proposition

Challenge: Cake’s investment proposition was narrow, and an existing fund partnership was approaching its end. Expanding into more assets required specialist partners, regulatory alignment, and a customer journey that could work within core banking limitations.

My contribution: I shaped a broader investment proposition and sequenced stock trading as the first launch. I connected market and customer opportunities with the regulated partner model and the technical constraints of the bank.

Result: The expansion acquired 6K+ accounts in one month, with an estimated $100K annual revenue uplift. The broader multi-asset proposition was phased; not every asset class launched at once.

- Defined the expansion opportunity: Assessed market trends, competitor offerings, and customer behavior to move beyond replacing a single investment product.
- Worked through regulatory and core constraints: Aligned the proposed journey and partner responsibilities with regulatory requirements and existing core banking capabilities.
- Led the partner-to-launch path: Secured partnerships and coordinated account opening, funding, integration requirements, and launch priorities. Stock trading was the first step in the broader roadmap.

[Full decision story](stories/cake-investment.html)

### Cake by VPBank — Build a travel platform for multiple partners and channels

Challenge: Cake offered travel through partner SDKs, leaving the experience tied to supplier interfaces and release schedules. Entering the $4B travel-booking market more deliberately required control of the customer journey and a model that could support multiple suppliers and channels.

My contribution: I reframed travel as a platform Cake could operate and distribute. An embeddable mini-app could own the booking journey while integrating specialist suppliers, and separate travel releases from the native banking app.

Result: The travel expansion drove 20% growth in value-added services revenue and supported credit-card cross-sell. The mini-app platform enabled multi-partner and cross-channel distribution.

- Connected opportunity to the business model: Combined market potential, customer needs, existing performance, and partner issues into a case for expanding the travel proposition.
- Designed for partners and channels: Defined a shared journey and booking model with specialist suppliers behind it. Used a mini-app architecture to support multi-partner and cross-channel distribution.
- Led the launch and portfolio connection: Drove partner solution design, requirements, architecture, and launch readiness, connecting travel booking to value-added services and credit-card cross-sell.

[Full decision story](stories/cake-travel.html)

### Cake by VPBank — Make AI-assisted payments useful at consumer scale

Challenge: An AI payment feature needed to fit an everyday banking task. Customers had to understand what the system had extracted, review the payment, and authorize it without unnecessary steps or uncertainty.

My contribution: I focused on the customer journey: simplify the path from payment information to a reviewable transaction, make the result transparent, and preserve explicit customer review and authorization.

Result: AI-assisted payments scaled to 500K transactions through simpler, more transparent journeys. The work gained media interest and awards for innovation.

- Redesigned the payment journey: Worked on the steps customers followed to use AI-assisted payments, reducing friction between providing payment information and reviewing the transaction.
- Made the AI output clear: Kept extracted payment information visible and reviewable so customers could understand and correct the draft before authorizing it.
- Carried the feature into adoption: Connected the journey redesign to use of AI-assisted payments at scale, rather than stopping at a prototype or a feature announcement.

[Full decision story](stories/cake-ai-adoption.html)

### Fundiin — Expand loan funding through a scalable multi-lender platform

Challenge: Fundiin’s growth was constrained by the capacity of its funding relationships. Adding institutions one at a time without a common loan model would make each integration and operating process harder to maintain.

My contribution: I led the business case and product design for a multi-lender platform, standardizing loan models and integration capabilities while accounting for the requirements of different financial institutions.

Result: Monthly loan funding capacity grew 10×, from $2M to $20M, through the platform and integrations across three financial institutions.

- Built the business case: Connected the funding constraint to the capacity the business needed and the product capabilities required to support more institutions.
- Standardized the lending model: Defined common loan models and integration requirements that could support multiple funding partners.
- Led integrations and launch: Coordinated the product design and launch across three financial institutions, connecting commercial requirements with technical and operating workflows.

[Full decision story](stories/fundiin-lenders.html)

### Fundiin — Find a new credit use case among existing low-risk borrowers

Challenge: Existing low-risk borrowers had credit needs beyond the use cases Fundiin already served. The opportunity was to offer a useful new way to use credit without asking customers to adopt an unfamiliar payment behavior.

My contribution: I identified the underserved borrower opportunity and launched QR Pay-Later on national payment rails. Familiar QR payments provided the interaction model for a new credit product.

Result: The product tripled monthly active users and reached 50% of company loan volume within eight months.

- Identified the borrower opportunity: Used customer discovery to understand an untapped use case among existing low-risk borrowers and frame the product opportunity.
- Designed around familiar payment rails: Connected the lending experience to QR payments on national rails, defining how customers would access and use the credit product.
- Owned the path from discovery to launch: Led product vision, roadmap, and cross-functional delivery to bring a new credit behavior into use.

[Full decision story](stories/fundiin-qr.html)

### Fundiin — Overhaul the lending core while the business keeps running

Challenge: The lending core needed to support growth while existing operations continued. A redesign affected workflows and dependencies across five departments, making migration and rollout part of the product problem.

My contribution: I led the overhaul from requirements through migration and rollout, aligning the departments around a shared operating model and sequencing the transition alongside the running business.

Result: The overhaul supported 4× revenue volume, reduced operating costs by 30%, and halved time-to-market.

- Connected requirements across departments: Aligned Engineering, Accounting, Business Development, Operations, and other stakeholders around the workflows and requirements the core needed to support.
- Led the infrastructure redesign: Translated operating needs into the core platform scope and coordinated the dependencies across the affected teams.
- Planned migration and rollout: Carried ownership beyond requirements into the transition, making migration and rollout part of the delivery plan.

[Full decision story](stories/fundiin-core.html)

### Fundiin — Design Fundiin’s first ML underwriting product with Risk and Data Science

Challenge: Manual underwriting work had to keep pace with a $2M monthly loan portfolio. Applying Fundiin’s first ML model required a clear role in the underwriting process and criteria for evaluating whether it was useful to Risk.

My contribution: I led the product design with Risk and Data Science: define evaluation criteria, the workflow around model output, and the rollout strategy. Data Science owned model development; my role connected the capability to underwriting decisions and operations.

Result: Manual underwriting workload was halved across the $2M monthly loan portfolio.

- Defined success with Risk and Data Science: Established evaluation criteria against the underwriting task so the first model could be assessed in the context of the work it needed to support.
- Designed the underwriting workflow: Defined how model output would enter the operating process and how human review fit around it.
- Planned the rollout: Worked with Risk and Data Science on the rollout strategy, connecting model evaluation to operational adoption.

[Full decision story](stories/fundiin-ml-risk.html)

### Fundiin — Make loan data ready for a national credit-bureau partnership

Challenge: A partnership with the National Credit Bureau required Fundiin’s loan-data models and regulatory reporting to support the relationship. This made the underlying data design part of the partnership opportunity.

My contribution: I connected partnership requirements to the product and data work, redesigning loan-data models and regulatory reporting so Fundiin could establish the credit-bureau relationship.

Result: The work secured Vietnam’s first fintech partnership with the National Credit Bureau and unlocked 10 new financial-institution partnerships. It also contributed to 70% lower bad debt.

- Connected the partnership to data requirements: Identified the loan-data and reporting work needed to support the National Credit Bureau partnership.
- Redesigned models and reporting: Led changes to the loan-data models and regulatory reporting rather than treating the partnership as a commercial agreement alone.
- Secured the partnership foundation: Brought the data and reporting work together with the partnership effort, creating a basis for further financial-institution relationships.

[Full decision story](stories/fundiin-credit-bureau.html)

### Fundiin — Build analytics around the decisions teams need to make

Challenge: Fundiin already collected some data, but tracking had developed through ad hoc logging rather than a deliberate analytics plan. Teams relied on the real-time operational database, and data extraction usually required a developer. The CEO maintained a large Excel analysis, while Product and other teams had limited access to analysis or had to wait for someone to prepare it. Collecting more logs alone would not establish which questions the data needed to answer.

My contribution: I treated analytics as a product for internal users. I started with the goals and decisions Product and leadership wanted to make, then worked backward to the metrics, cohorts, events, and properties those questions required. This made the collection plan and dashboard scope follow business questions instead of the fields that happened to be available in the operational database.

Result: Standardized data collection and self-service SQL dashboards cut decision-making time by 40%. Product and senior leadership could independently track performance and prioritize improvements.

- Started with the decisions: Worked from the goals and questions Product and leadership needed to answer before deciding what additional data to collect. This replaced an approach driven by whichever logs and database fields were already available.
- Defined a tracking convention: Specified which events and properties should be recorded, what they were intended to measure, and how cohort definitions related to the analysis. The convention gave teams a shared basis for tracking and interpretation.
- Connected the plan to implementation: Worked with Engineering to implement the tracking requirements and made the collection plan consistent with the questions the dashboards needed to answer. My role connected product goals, event design, and delivery.
- Built self-serve SQL dashboards: Consolidated fragmented product data into dashboards for performance tracking and prioritization. Leadership gained clearer analysis alongside the manual Excel work, and teams had a more direct way to answer recurring questions.
- Made the data understandable to other teams: Documented the tracked events, cohort conventions, and available data. That guidance helped teams use the analysis and reduced their reliance on developer-led extraction for routine decisions.

[Full decision story](stories/fundiin-analytics.html)

### Fundiin — Grow product capability through PM development and partner initiatives

Challenge: Fundiin’s product capability needed to grow alongside its platform and partner work. Recruiting and training PMs, and shaping external initiatives, were part of building that capability.

My contribution: I scaled recruiting and training frameworks, mentored five PMs, and led partner initiatives with Visa and Google Accelerator. I worked on product scope from the terms-negotiation stage through execution.

Result: The work earned the Rising Star Award and combined five PMs mentored with recruiting, training, and partner-initiative leadership.

- Scaled recruiting and training: Developed PM recruiting and training frameworks to support the growing product organization.
- Mentored five PMs: Worked directly with five PMs to develop their product capability alongside the organization’s delivery responsibilities.
- Carried partner initiatives through execution: Led initiatives with Visa and Google Accelerator, connecting terms negotiation to product scope and execution.

[Full decision story](stories/fundiin-leadership.html)

### ZaloPay · VNG — Launch ZaloPay’s first cross-border remittance product

Challenge: ZaloPay had domestic wallet infrastructure but no cross-border remittance product. Entering a $16B market required partnerships, fund flows, legal and finance alignment, technology delivery, and go-to-market planning to function as one service.

My contribution: I led a 30+ member group across Business, Legal, Finance, and Engineering. The product used partners for international reach while extending ZaloPay’s domestic wallet and payout capabilities.

Result: ZaloPay’s first cross-border remittance product launched in six months, opening a new revenue stream in a $16B market.

- Defined the partner-led service: Connected overseas partner reach with domestic wallet, bank connectivity, recipient payout, and operating requirements.
- Aligned a 30+ member team: Coordinated Business, Legal, Finance, and Engineering across partnership decisions, dependencies, and technology delivery.
- Led delivery through GTM: Mapped compliance, settlement, reconciliation, recipient support, and launch readiness into one plan, carrying the product through go-to-market.

[Full decision story](stories/zalo-remittance.html)

### ZaloPay · VNG — Turn enterprise partner needs into shared payment APIs

Challenge: Enterprise partners needed different money-movement capabilities: collecting payments, sending payouts, and reserving funds before final settlement. Each partner’s business model had to translate into a usable product and integration path.

My contribution: I defined collection, payout, and pre-authorization APIs, managed pitches, and led integrations with Google, ByteDance, Grab, and Lazada. Shared capabilities provided a foundation while partner-specific needs remained explicit.

Result: Across the enterprise portfolio, ride-hailing transactions grew 50%, payout volume grew 40%, and the integrations acquired 100K users. These are portfolio results, not separate claims for each named partner.

- Connected pitches to solution design: Worked through partner opportunities and business models, translating the commercial conversation into the right payment capability.
- Defined three API product areas: Shaped collection, payout, and pre-authorization flows, including the fund-flow, ledger, and operating requirements behind them.
- Led integrations to launch: Coordinated requirements, documentation, testing, partner readiness, go-live, and operating contacts across both companies.

[Full decision story](stories/zalo-apis.html)

### ZaloPay · VNG — Improve conversion by finding the actual payment failure

Challenge: The payment journey lost users between intent and completion. Looking only at aggregate conversion hid different causes: incomplete instrumentation, errors in partner-specific flows, and genuine customer confusion. A drop on a chart told us where to investigate, but did not explain what needed to change.

My contribution: I combined SQL and Python product-health analysis with more than 30 customer interviews and usability testing. The research challenged an initial layout hypothesis: segmented behavior and customer accounts pointed to downstream reliability issues, changing what we prioritized before further UX experiments.

Result: Payment conversion improved by 20% across 15+ partners through product-health analysis, 30+ customer interviews, 10 A/B-tested experiments, and new feature releases.

- Fixed measurement and segmented the funnel: Repaired missing events and analyzed product health by partner, journey step, device, and failure behavior using SQL and Python.
- Tested the explanation with customers: Conducted 30+ customer interviews and paired that insight with usability testing. The evidence challenged the initial layout explanation and redirected attention to reliability.
- Experimented and shipped changes: Executed 10 A/B-tested funnel experiments and drove feature releases, connecting the diagnosed problems to improvements across 15+ partners.

[Full decision story](stories/zalo-payment-conversion.html)

## Interests

Street photography, Contemporary art, Indie music, Hiking

## Links

- Linkedin: https://www.linkedin.com/in/hieu-ng-trung/
- Github: https://github.com/hieu-nguyen-nth
- Blog: https://substack.com/@hieutnguyen

Professional background is based on the resume supplied by Hieu Nguyen on November 1, 2026. Project descriptions are based on the linked repositories. This profile is an introduction, not a complete resume.
