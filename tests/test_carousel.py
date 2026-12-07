"""Featured quote carousel behaviour and accessibility state.

Since Nov 6, 2026 each slide leads with the article: the publisher
masthead, the date, and the headline. The quote itself waits behind
"Read my quote", a native <details>. The owner asked for this because the
quote cards, with his name and title on every slide, were too much.
"""

from __future__ import annotations

import unittest

from helpers import BrowserTestCase


# Every quote, oldest first: its headline, and the quote word for word as
# published, spelling included ("favour", "prioritise"). The first six
# are the quotes the slides' screenshots and quote cards showed before
# Nov 6, 2026. The twenty-nine added Nov 20-21, 2026 were read off the
# live publisher pages, not the submitted-answer files: the published
# text can differ from what was submitted, and three of the seventeen
# file-sourced candidates did. The eleven added Nov 26, 2026, placements
# #36 to #46, were read off the live publisher pages the same way.
# The one added Nov 28, 2026, placement #47, was read off the live
# publisher page the same way. The three added Nov 29, 2026,
# placements #48 to #50, were read off the live publisher pages the
# same way. The three added Nov 30, 2026, placements #51 to #53,
# were read off the live publisher pages the same way. The twelve added
# Nov 30, 2026, placements #54 to #65, were read off the live publisher
# pages the same way. The fourteen added Dec 7, 2026, placements
# #66 to #79, were read off the live publisher pages the same way
# (the InformationWeek quote is the owner-approved direct quote).
# The carousel shows them newest first since Nov 26, 2026 (SHOWN).
SLIDES = [
    (
        "EU AI Act: Training Data Requirements in 2026",
        "In practice, most teams have a labeling pipeline and a policy document, but no lineage. "
        "They can't tell you where a given training row came from, what transformations it went "
        "through, or whether the distribution that produced it has drifted since. A policy on "
        "paper and a safeguard inside the pipeline are not the same thing.",
    ),
    (
        "Golden Dataset: How to Build Trusted AI Evaluation Data",
        "A golden dataset is one whose lineage is auditable and whose behavior is continuously "
        "validated against the world it claims to represent. If you can't reconstruct how a "
        "dataset was built or detect when it stops matching production reality, the label "
        "accuracy is decoration.",
    ),
    (
        "How Data Teams Balance Access and Privacy",
        "Take one defect - a column renamed by an upstream team, or the loss of 20% of a day's "
        "events due to partial outages.",
    ),
    (
        "How Analytics Teams Turn Data Into Everyday Decisions",
        "A dashboard becomes part of regular decisions when it stops being a place people visit "
        "and starts showing up where the decision already happens.",
    ),
    (
        "How Software Leaders Make Room for Technical Debt",
        "Technical debt gets roadmap space on our team because we stopped asking for it as a "
        "favour and started planning it as a category.",
    ),
    (
        "How Software Product Teams Prioritize Customer Requests",
        "We prioritise the roadmap by asking what each item makes possible, and what waiting costs.",
    ),
    (
        "22 Ways to Justify Major IT Investments to Skeptical Executives",
        "IT investment cases fail when they are written in IT language: platforms, versions, architecture. "
        "They succeed when they are written as the business outcome the spending protects or creates.",
    ),
    (
        "How Software Teams Build Trust During Outages",
        "Silence is what customers fill with their worst guesses. A short message on schedule, saying what "
        "we know, what we do not know yet, and what we are doing next, reads as competence because it is "
        "verifiable.",
    ),
    (
        "How IT Leaders Build Trust in Business Data",
        "In my work, trust improves when every shared metric has one certified definition, calculated in "
        "one place, with its lineage visible.",
    ),
    (
        "How Data Leaders Communicate Uncertainty With Confidence",
        "It helps to state what the data cannot prove alongside the estimate itself, in the same view, so "
        "stakeholders act on the number with its limits in front of them.",
    ),
    (
        "How Engineering Teams Reduce Single-Person Knowledge Risk",
        "The risk is rarely that the one engineer leaves. It is that they go on holiday during the one "
        "incident their system produces all year.",
    ),
    (
        "How to Help High School Graduates with Limited Work Experience Answer Behavioral Interview Questions",
        "The mistake I correct first, with the early-career people I mentor, is the belief that behavioral "
        "questions require a job. They do not. They require evidence, and a high school graduate has more "
        "of it than they think.",
    ),
    (
        "How to Scale Managed Data Labeling for Computer Vision",
        "In annotation work, the bottleneck is validation at volume: labels keep arriving, but checking "
        "them takes longer than producing them, so errors found late mean rework across the whole dataset "
        "instead of a quarantined batch caught at intake.",
    ),
    (
        "How Engineering Teams Keep Technical Debt From Slowing Product Delivery",
        "Technical debt becomes urgent at a specific moment: when it starts charging interest on every "
        "unrelated change.",
    ),
    (
        "Turn Artificial Intelligence Pilots Into Lasting Business Value",
        "My test for a new initiative is simple. Name the weekly decision it changes, name the owner of "
        "the data it stands on, and name how you will know in ninety days whether it worked.",
    ),
    (
        "How Analytics Teams Turn Dashboards Into Daily Decisions",
        "We cut the front page down to the handful of numbers tied to decisions people made every week, "
        "and moved everything else a click away.",
    ),
    (
        "Cybersecurity Compliance: Essential Tools and Resources",
        "The resource I rely on most is not a vendor product. It is the practice of writing data validation "
        "and policy checks as code inside the pipeline, backed by a lineage record that shows where a field "
        "came from and which checks it passed.",
    ),
    (
        "The Biggest Concerns About Autonomous Vehicle Security",
        "The honest answer is that a hacked autonomous vehicle is not mainly a driving problem. It is a "
        "data problem.",
    ),
    (
        "Email Personalization for Every Customer: Tips and Examples",
        "Personalization that earns its keep is not using someone's name. It is proving you looked at their "
        "actual situation before you wrote.",
    ),
    (
        "Community Engagement In Smart Infrastructure: Best Practices & Success Stories",
        "When the community's fingerprints are on the definitions, later disagreements are about trade-offs "
        "everyone already understands.",
    ),
    (
        "Decoding Web3 Success: Insights from Industry Leaders",
        "A Web3 business that wants to last should publish how each headline figure was produced.",
    ),
    (
        "Blockchain for Good: Real-World Examples of Transparency in Charity",
        "Donors do not really have a transparency problem. They have a provenance problem.",
    ),
    (
        "How Software Teams Keep Customer Trust During Incidents",
        "Trust is protected by the corrections too. When our early understanding turns out wrong, we say so "
        "in the same channel, at the same prominence, without burying it in a longer update.",
    ),
    (
        "22 Unconventional Contract Clauses That Protected Businesses From Major Problems",
        "The clause I push for in platform and data tooling contracts is an evidence checkpoint with a clean "
        "exit: staged payments tied to the tool proving itself on our data at set intervals, and a no-penalty "
        "termination right if the evidence does not arrive.",
    ),
    (
        "How Business Leaders Protect High Performers From Burnout",
        "When a high performer starts showing signs of burnout, my first decision is to treat it as a "
        "workload design problem, not a resilience problem.",
    ),
    (
        "Prioritize Technology Modernization Before Risk Grows",
        "An aging system earns modernization when the cost of staying starts exceeding the cost of moving, "
        "and in my experience that crossover shows up in three places before it shows up in any strategy "
        "document.",
    ),
    (
        "How Data Teams Make Better Data Retention Decisions",
        "My rule is simple. Keep the trusted, well described output that teams actually query. Keep the raw "
        "input only long enough to reprocess it if a check fails or a source changes. After that, retention "
        "should be a decision, not a default.",
    ),
    (
        "How Engineering and Product Teams Resolve Customer Priority Conflicts",
        "Our principle is to split the request by trust, not by effort. We ask which part of the feature "
        "can be built on data we already validate and would defend to the customer today, and which part "
        "depends on data that still needs work.",
    ),
    (
        "Software Team Onboarding Practices That Help New Hires Contribute Sooner",
        "The change that made the biggest practical difference for us was treating onboarding as a "
        "documentation problem before treating it as a mentoring problem.",
    ),
    (
        "Data Leaders Share Ways to Build Lasting Adoption",
        "Teams will adopt a slower process that they trust. They will not keep using a faster one that "
        "leaves them guessing.",
    ),
    (
        "How IT Leaders Build Shared Priorities Across the Business",
        "Shared priorities do not come from a meeting where everyone lists what they want. They come from "
        "agreeing, in advance, on how competing requests will be judged.",
    ),
    (
        "How Software Leaders Reduce Technical Debt Without Stalling Delivery",
        "I rank technical debt by how often it touches customers. Debt in a part of the product that ships "
        "changes every week costs far more than debt in code nobody opens.",
    ),
    (
        "How Software Teams Reduce Risk From Critical Knowledge Gaps",
        "Reducing key person risk is not about spreading people thin. It is about making sure critical "
        "knowledge is shared through real work, clear notes on checks and failures, and gradual ownership.",
    ),
    (
        "Where Teams Let AI Act Without Asking",
        "The playbook had to be bounded, so it could only act inside its own scope. It had to pass an "
        "evaluation set written for that specific playbook.",
    ),
    (
        "25 Due Diligence Techniques for Evaluating Software Vendors Beyond Sales Presentations",
        "I never evaluate a data or AI tool on the vendor's demo data. My due diligence technique is to "
        "hand the vendor a test set we built ourselves: real-shaped data with known defects planted in it, "
        "duplicates, broken joins, values that drift out of range, records that should never pass "
        "validation.",
    ),
    (
        "How Software Teams Build Customer Trust During Outages",
        "I'm a software development engineer at Amazon Advertising, and I have been the person writing "
        "customer-facing updates during incidents on the insights platform my team runs. My rule for the "
        "first message is simple: say what is affected, say what we know, and say when the next update "
        "will come. I do not wait for the root cause, because customers are making decisions with or "
        "without us, and silence just hands the explanation to rumour.",
    ),
    (
        "How Customer Service Teams Rebuild Trust After Negative Feedback",
        "I start with what I can say is true, and I say it plainly. When a customer gives negative "
        "feedback after a disappointing experience, I name the specific change that caused it, its likely "
        "cause, and one concrete next step. I do not defend the old numbers and I do not promise a fix "
        "I cannot guarantee.",
    ),
    (
        "How IT Leaders Make Everyday Work More Secure",
        "The secure choice has to be the easy choice, or people will route around it under deadline "
        "pressure, and they will be right to. Where I work, the approach that holds up is to move "
        "security into the defaults of the systems people already use, instead of adding review steps "
        "they have to remember.",
    ),
    (
        "How Software Teams Build Better Engineering and Product Alignment",
        "The habit that made the biggest difference on my team is a short monthly review where every "
        "roadmap item has to restate its case in three lines: who it serves, what changes for them, and "
        "what it costs to delay by one quarter. Requests arrive as features. The honest unit is a "
        "decision or an outcome: a launch that cannot happen, a customer workflow that stays manual, a "
        "platform deadline that does not move.",
    ),
    (
        "How Analytics Teams Keep Work Focused on Business Value",
        "My test is simple: name the decision the initiative changes, and the date that decision gets "
        "made. If nobody can name both, the work is producing reports, not solving a problem.",
    ),
    (
        "How to Build Trust With Proactive Customer Communication",
        "I contact them right away if the problem affects a decision the customer is about to make. I "
        "only wait when the problem is still a suspicion and I have nothing concrete to tell them yet. "
        "The test is easy.",
    ),
    (
        "How Analytics Teams Catch Data Quality Problems Earlier",
        "I rank data quality issues by decision exposure: what decision is being made from this data, and "
        "when. An error in a feed behind a live advertiser report outranks a larger error in a dataset "
        "nobody has opened in a month. The second question is blast radius.",
    ),
    (
        "How IT Leaders Build Trust During Service Outages",
        "The practice that preserved trust in our incidents is a fixed update rhythm with honest content: "
        "what we know, what we do not know yet, and when the next update lands. Leaders can absorb bad "
        "news.",
    ),
    (
        "How Engineering Leaders Build Trust Through Better Feedback",
        "Feedback stops being a surprise when it attaches to the work while the work is still current. On "
        "my team that means the review cycle carries it: code reviews and design reviews where comments "
        "land on a specific decision, in writing, within days of the decision being made.",
    ),
    (
        "6 Nervous Habits and Communication Mistakes High School Graduates Should Eliminate Before Interviews: How to Address Them",
        "The habit I coach my mentees out of first is narrating their own nervousness. Opening with an "
        "apology for having no experience, or filling every pause with commentary about how nervous they "
        "are, spends the interviewer's attention on the apology instead of the evidence.",
    ),
    (
        "How Software Teams Keep Technical Debt From Stalling Progress",
        "We decide by cost of delay, stated out loud. A debt item earns attention now when it is blocking "
        "something with a date on it, a launch, a version deadline, a partner commitment, or when it is "
        "quietly taxing every change the team makes. Debt that is merely ugly, in a part of the system "
        "nobody is touching, we live with on purpose, and we say so, so living with it is a decision "
        "rather than drift.",
    ),
    (
        "25 Ways to Measure ROI on Digital Transformation Investments",
        "The best way I have found to measure ROI is to link the investment to a weekly decision, with a "
        "named owner and a date by which to judge it. I don't measure ROI by the size of the investment, or "
        "the amount of work delivered. I measure it by whether the decision the investment was supposed to "
        "inform became easier, faster or more trustworthy.",
    ),
    (
        "Hiring for Software Team Fit",
        "The clearest signal I get is from pairing the candidate with the person who owns a real piece of "
        "work. A coding exercise shows me what a candidate knows. A short session on real work shows me how "
        "they ask questions when they do not know something, and whether they leave the work easier for the "
        "next person to pick up.",
    ),
    (
        "Prioritizing Analytics Requests Across Business Teams",
        "When requests outnumber capacity, I make every request state its case the same way. In our monthly "
        "roadmap review, every item restates its case in three lines: who it serves, what changes for them, "
        "and what it costs to delay. We rank by cost of delay. A request that cannot say what waiting costs "
        "goes to the back of the queue, however senior the person asking is. That rule keeps the argument on "
        "the work itself.",
    ),
    (
        "Communicating Software Delivery Estimates to Business Leaders",
        "I help business leaders understand uncertainty by putting it in the estimate itself, in plain terms. "
        "I present an estimate as a range with a reason. I say what the number depends on and what would "
        "change it. That is the same practice we use for data. We publish conversions as estimates with "
        "provenance, so anyone reading them can see how much is observed and how much is estimated. An "
        "estimate with its provenance attached is easier to trust than a single confident date.",
    ),
    (
        "How Analytics Teams Reduce Technical Debt Without Disrupting Reporting",
        "The reports keep running. I reduce technical debt one family at a time. I don't stop the reports to "
        "clean up the pipeline behind them. I migrate one insight family at a time to the new refresh, and "
        "keep the old refresh running for that family until the new one is clean. That's what we did with the "
        "incremental refresh work. We removed 4,290 lines of legacy pipeline code. We transitioned insight "
        "families one at a time. When one family lagged, we paused, fixed its mapping, and moved on only "
        "when the refresh was clean. The report they relied on was still there and we fixed the family "
        "behind it. So the colleagues never lost a report. The lesson that changed the way we prevent new "
        "complexity is that technical debt becomes urgent when it accrues interest on every unrelated "
        "change. A little debt in a shared pipeline slows down every subsequent change, because every change "
        "has to work around it. So I think of platform health as system rent. Before feature planning "
        "begins, a fixed portion of capacity is allocated to that work, and that portion does not change as "
        "a deadline gets tight. I also turn away new complexity on the doorstep. A new source record must "
        "be mapped to an entity ID, validated at ingestion, and assigned an evaluation set before it can "
        "enter a playbook. If it doesn't pass those checks, it's not coming in. That's the same gate I use "
        "for an agent. It is a production workload. I demand evaluation gates, observability and rollback "
        "before it ships. The cleanup taught me that debt is not a one-time project. It is a rent I pay "
        "every month, so it never gets big enough to interrupt the reports again.",
    ),
    (
        "How Software Teams Deliver Major Changes Without Disrupting Customers",
        "I decide how much change to take on at once by asking myself what can be validated by the team "
        "before the next release. If a change can't be validated and rolled back on its own, it is too big "
        "to do in one shot. That's the test I use for an agent, too. It is a production workload. I demand "
        "evaluation gates, observability and rollback before it ships. A big change that can't get through "
        "those gates alone, is not a big change. It's a whole bunch of changes disguised as one. The most "
        "useful planning decision was to sequence the work by insight family, and continue to run the old "
        "refresh for each family, until the new one was clean. When we did our incremental refresh, we "
        "removed 4,290 lines of old pipeline code. We didn't stop the reports to do so. We moved families "
        "one by one. When one family lagged we paused, fixed its mapping, and moved on only when the "
        "refresh was clean. Only one family moved at a time, so customers kept the reports they depended "
        "on, and the team kept its planned work. I also protected capacity for the change itself. I think "
        "of platform health as system rent which is a set percentage of capacity that is off the table "
        "before feature planning even starts and that percentage doesn't change when a deadline is "
        "approaching. In our monthly roadmap review, each item re-justifies itself in three lines and I "
        "rank what's left by its cost of delay. A family that keeps a decision waiting costs more than one "
        "that can wait for the next review. That gave the team a clear order and gave customers a clear "
        "reason why their report was safe while we worked behind it.",
    ),
    (
        "How IT Leaders Handle Unsanctioned Business Software",
        "I don't begin with a ban on the tool. I begin by asking what problem it solved that the formal "
        "process did not. A business team that adopts software outside IT is telling me the formal process "
        "was too slow, or it did not cover their case. If I ban the tool, I lose the initiative and the "
        "team finds another tool. If I bring it in, I have to make it safe. The boundary I'm using is the "
        "same gate I use for an agent. A tool can only make it into our work if it can be mapped to the "
        "entity IDs it touches, validated at ingestion, and given an evaluation set and a named owner. I "
        "wrote about this for Platform Engineering: an agent is a production workload, and I demand "
        "evaluation gates, observability and rollback before it ships. I use the same test for an "
        "unsanctioned tool. If it cannot pass those checks, it stays outside, and I very clearly state what "
        "it would have to pass. The most helpful conversation was in our monthly roadmap review. Each item "
        "re-makes its case in three lines. The team who introduced the tool has to re-make its case against "
        "the formal process. Usually that conversation reveals the real gap. This is how we dealt with a "
        "source with no clean mapping in our incremental refresh work. We didn't push it into the refresh. "
        "We stopped, fixed its mapping, and only moved on when the refresh was clean. The team maintained "
        "the initiative because the tool was not banned. It was put in a safer arrangement with a named "
        "owner, a data contract and a date to judge it by.",
    ),
    (
        "How Semiconductor Teams Turn Technical Risks Into Timely Decisions",
        "The practice that gets leaders to act when my team finds a significant technical risk is to "
        "communicate it the way we communicate an outage. Impact first, workaround second, next update "
        "time third, and cause only when it is confirmed. One risk described as a technical detail gets "
        "put off. One risk described as its impact on the refresh, on the advertisers waiting on it and "
        "on what we will do if it lands, gets a decision. The one thing that has helped us get to a "
        "timely decision is the three-line case that we restate every monthly roadmap review: the "
        "outcome, the decision it changes and the owner. A risk that can't be restated that way is not "
        "ready for a decision, so we go back and find the impact before we ask for one. In our "
        "incremental refresh work, we stopped and fixed the mapping of an insight family when it lagged, "
        "rather than push on. The cost of delay was visible: a family that slips is a refresh advertisers "
        "wait on. Ranking by cost of delay makes the trade-off concrete for leaders, and platform health "
        "is protected as system rent before feature planning, so the risk is never framed as engineering "
        "vs delivery. The framing is: what slips, for whom, and when will we know. If we have an "
        "unconfirmed cause we withhold that and say so. A guessed cause costs more trust than an honest "
        "unknown.",
    ),
    (
        "Common Cybersecurity Compliance Misconceptions Debunked",
        "The misconception I run into most is that passing a compliance audit means the data is actually "
        "protected.",
    ),
    (
        "Effective Vendor Management in the Cloud: Lessons Learned",
        "The lesson that cost me the most time to learn is that a cloud vendor relationship is a data "
        "relationship. The contract, the account calls, the roadmap sessions, all of that matters less "
        "than one question: when the vendor changes something on their side, how do you find out, and how "
        "fast. Vendors upgrade schemas, deprecate fields, and adjust behaviour in ways that are routine "
        "for them and breaking for a pipeline that trusted the old shape. If your first notice is a wrong "
        "number in a report your customers read, the relationship was never managed, whatever the meeting "
        "calendar says.",
    ),
    (
        "Overcoming The Challenges Of Sustainable Transit: Insights From City Planners",
        "In my opinion the biggest obstacle is not technology and not even money in total. It is how the "
        "money is shaped. Cities find it far easier to fund a new line, a new fleet, a ribbon-cutting, "
        "than to fund the unglamorous operations that make transit worth using every day: frequency, "
        "reliability, clean stations, working real-time information.",
    ),
    (
        "DeFi Interoperability: Experts Weigh In On Its Potential",
        "Interoperability in DeFi is usually discussed as a movement problem: how an asset gets from one "
        "chain to another. Bridges solve movement. The failures start after the asset arrives, because "
        "what arrived is not quite what left. Two chains can hold tokens with the same name that carry "
        "different issuers, different reserves, and different rules. Systems downstream treat them as "
        "identical because the symbol matches. That is a data problem wearing a finance costume, and I "
        "have watched the same mistake in ordinary enterprise pipelines for years: two fields with the "
        "same name, quietly meaning different things, joined together by someone who trusted the label.",
    ),
    (
        "Tech Sustainability: Expert Advice for a Greener Future",
        "My advice to tech companies is to treat data retention as a sustainability decision, because it "
        "is one, whether it is labelled that way or not.",
    ),
    (
        "Building Trust In Autonomous Vehicles: Insights From Industry Leaders",
        "Trust in autonomous vehicles will not be built by safety statistics, because the public cannot "
        "check them. A company announces millions of miles driven and a crash rate better than human "
        "drivers, and a reasonable person has no way to know what counted as a mile, what counted as a "
        "crash, or which hard drives full of edge cases were left out. In measurement work, I wrote that "
        "a figure should be read as an estimate with provenance: how much of it was seen, how much was "
        "inferred, how it might still change. Safety numbers deserve the same treatment, and the "
        "companies that publish their definitions alongside their numbers will be believed sooner than "
        "the ones with the largest numbers.",
    ),
    (
        "Overlooked Limitations of Blockchain: Insights from Experts",
        "The drawback I see overlooked is that immutability collides with ordinary data obligations. My "
        "work is data governance, and the rules there are unglamorous: data has retention limits, records "
        "get corrected, and some data must be deleted on schedule or on request. A ledger designed so "
        "nothing can ever be removed does not exempt anyone from those rules. It just makes obeying them "
        "harder. Bad data, unlawful data, or a plain mistake written to a chain stays there, and the "
        "organisation still owns the consequences.",
    ),
    (
        "Leveraging Risk: Crypto & Forex Traders Share Their Strategies",
        "My work is building data and AI systems at Amazon Advertising, where the expensive mistakes are "
        "the ones that amplify quietly. That is how I look at leverage. It does not change whether you "
        "are right about a trade. It changes how much being wrong costs, and how fast it costs it.",
    ),
    (
        "Staying Ahead of the Curve: Cybersecurity Regulations and Compliance",
        "I stopped treating regulation as reading material a while ago. A new rule, read once and filed, "
        "changes nothing in a system. What works is treating a regulation the way an engineer treats a "
        "requirements change: someone owns it, it gets translated into specific controls, and each control "
        "ends up attached to a data flow with a test that shows whether it is actually happening. That "
        "translation step is where most companies quietly fail. The legal summary circulates, everyone "
        "nods, and the pipelines keep doing what they were doing.",
    ),
    (
        "Fostering Collaboration in Digital Identity Management: Tips & Resources",
        "I build data pipelines and access controls around them, so I deal with the same question identity "
        "teams deal with: who should be able to reach what, and how do you prove it later.",
    ),
    (
        "Improving Transit Stop Safety: Recommendations From The Community",
        "One specific recommendation: treat every bus stop and station as a source of data, and close the "
        "loop visibly when the data says something is wrong.",
    ),
    (
        'CIOs: The AI model you validated is already scheduled to die',
        "Lineage has to carry model versions as nodes. Leave them out, and the graph has a hole right where the risk is. Once you can see the dependency, a retirement notice has an owner and a clock attached to it. Before that, it's just a surprise.",
    ),
    (
        'Prioritizing Security Risks in Software Development',
        'When feature deadlines and security work compete, I rank risks by exposure first, then by external deadlines, then by change tax. Exposure is what the risk can reach. A risk with wide exposure goes first even when it means a feature slips.',
    ),
    (
        'Using Business Metrics Without Creating Bad Incentives',
        'I learned this from publishing conversion numbers. Conversions in our system are part observed and part estimated, with delayed postbacks, so we publish them as estimates with the provenance attached: what was observed and what was estimated. Once a number ships without that context, teams start optimizing the number and lose sight of the outcome it was meant to measure.',
    ),
    (
        'How Data Teams Avoid Misleading External Data',
        'I judge an outside source by its lineage, not by its reputation. Before any external figure influences a business decision, I need to know where it came from, what was included and excluded, and how it was produced. If the source cannot show that, I do not use it, however plausible the number looks. That is the same rule I use for our own data: trust comes from one validated source teams can check, and a figure earns trust when the team can trace how it was produced.',
    ),
    (
        'How Software Engineering Leaders Reset Troubled Projects',
        'I reset the plan by cutting scope, not by compressing the schedule. When a project starts missing early milestones, the honest signal is that the plan was wrong, not that the team is slow. I bring the missed milestone to our monthly roadmap review, where every item restates its case in three lines: what it changes, who it affects, and what comes next. The item that cannot make its case in three lines is the one that gets cut or moved. That is how I protect the team from rushed work: the deadline moves because the work changed, and the team sees the reasoning in the same place every month.',
    ),
    (
        'How Technology Leaders Preserve Critical Team Knowledge',
        "I make knowledge shared before it is urgent. The practice that has made transfer reliable in our team is writing knowledge down as code and as playbooks, not as documents that go stale. Our agents run inside bounded playbooks, and every playbook has an evaluation set, a named owner, and an audit log. When someone leaves, the playbook stays, and the next person can run it, read its evaluation set, and see its audit log. Knowledge that lives in one person's head leaves with them. Knowledge that lives in a playbook stays.",
    ),
    (
        'How Customer Teams Re-Engage Stalled Customer Relationships',
        'I re-engage with one message that names a specific change, its likely cause, and one concrete next step. When a customer goes quiet after an engaged start, I do not send a generic check-in. I look at what changed in their numbers since we last heard from them, and I write about that one change. For retention, the message that works names the specific change, its likely cause, and one concrete next step. The customer can see I am writing about their work, not about my pipeline.',
    ),
    (
        'Balancing Features and Software Maintenance',
        'The decision I keep coming back to is the incremental refresh we did in October 2026. We removed 4,290 lines of legacy pipeline code, one insight family at a time, each with a named owner, validation checks at ingestion, and lineage from the source record to the entity ID. We did it in small slices instead of one big rewrite.',
    ),
    (
        'How Software Teams Turn Customer Support Patterns Into Lasting Improvements',
        "If a support pattern repeats over and over, I think of it as a data problem first, not a training problem. The question I have is, if it's the same bad record that keeps coming up, or different records that keep failing in the same way. If the same record keeps coming back, the fix is at the source: a validation check on ingestion, or a mapping that needs fixing. If other records fail similarly, the problem is in the product, a missing check or an invisible lineage. Guidance and training only come after that, because training people to work around a broken check just teaches them to live with the symptom. The lesson is from our incremental refresh work. If an insight family was lagging we would stop, fix the mapping and only proceed once the refresh was clean, rather than moving ahead on stale data. We retired 4,290 lines of legacy pipeline code one family at a time, and the families that lagged were the ones whose mappings needed fixing.",
    ),
    (
        '23 Ways GitHub And GitLab Are Improving Code Management And Software Development Workflows',
        'The most important improvement is that code review became a gate, not a courtesy. In my work building advertiser analytics and insight systems, a change doesn’t land until it’s been reviewed and validated, just like an agent action doesn’t land until it’s been validated and an audit log sits behind it. GitHub and GitLab made that gate practical. A pull request has the change, the review, the checks that ran, and the decision all in one place. I can trace a production change back to the review that approved it. That traceability has improved our workflows.',
    ),
    (
        '25 Ways Machine Learning Personalizes Operational Responses to Customer Segments',
        'Machine learning personalizes our operational responses through the audience strategy agent. It runs 24 governed playbooks in production, and each playbook is a bounded response to a segment of advertisers. A playbook runs without separate approval only when it is bounded, has passed a playbook-specific evaluation set, retries are idempotent, every action is validated before it lands, and an audit log is kept. Anything outside a playbook needs human sign-off. The personalization lives in the playbook. A segment gets the response that was evaluated for it, and nothing else.',
    ),
    (
        'Balancing Speed and Quality in Software Releases',
        'Under pressure, I decide what must be fixed before release by asking what the user will lose if it ships broken, and whether we can see it coming. Detection latency is the metric that matters to me: a problem we find quickly does less damage than one we find after release. Validation at ingestion runs as declarative checks, so a bad record is stopped early, and we watch the failure modes that show up most often — schema drift, skew, and late-arriving data.',
    ),
    (
        'Improving Software Engineering Incident Response',
        'During a production incident, restoring service comes first, and understanding the cause comes second. I separate the two in the room, and in the notes. For communication, I use a simple rule: state the impact, the workaround, and the next update, and withhold an unconfirmed cause and say so. That keeps the team focused on the fix, and it keeps a guess from becoming the story of what happened.',
    ),
    (
        'Assigning Ownership for Business Data Quality',
        'The next step is to catch errors where they enter. Validation at ingestion runs as declarative checks, so a bad record is stopped early and the check itself names the problem. We watch the failure modes that show up most often — schema drift, skew, and late-arriving data — and we measure detection latency, because a problem found quickly is a problem that has done less damage.',
    ),
]
SHOWN = SLIDES[::-1]

SLIDE_STATE = """() => [...document.querySelectorAll('#quoteCarousel .slide')].map(s => {
    const link = s.querySelector('figcaption .slide-title a');
    const quote = s.querySelector('details.slide-quote blockquote');
    return {
        title: link ? link.textContent.trim() : null,
        href: link ? link.href : null,
        cite: quote ? quote.cite : null,
        quote: quote ? quote.textContent.trim() : null,
        open: !!s.querySelector('details.slide-quote[open]'),
        pictures: [...s.querySelectorAll('img')].filter(i => !i.classList.contains('pub-logo')).length,
        text: s.textContent
    };
})"""
ACTIVE = "[...document.querySelectorAll('#quoteCarousel .slide')].findIndex(s => s.classList.contains('on'))"
TRACK_HEIGHT = "Math.round(document.querySelector('#quoteCarousel .carousel-track').getBoundingClientRect().height)"


# The counter as a sighted visitor sees it: everything but the
# screen-reader words ("Quote", "of").
COUNT_SHOWN = """() => { const c = document.querySelector('#quoteCarousel .carousel-count');
    return [...c.childNodes].filter(n => !(n.classList && n.classList.contains('sr-only'))).map(n => n.textContent).join('').replace(/\\s+/g, ' ').trim(); }"""

class CarouselTest(BrowserTestCase):
    def test_the_counter_tracks_the_active_slide_and_next_advances(self) -> None:
        carousel = self.page.locator("#quoteCarousel")
        carousel.scroll_into_view_if_needed()

        slides = carousel.locator(".slide")

        # 79 slides since Dec 7, 2026: the six from Sep 30 to Nov 4,
        # then twenty-nine more, placements #7 to #35, eleven more,
        # placements #36 to #46, one more, placement #47, and three more,
        # placements #48 to #50, and three more, placements #51 to #53, and
        # twelve more, placements #54 to #65, and fourteen more,
        # placements #66 to #79. The counter replaced 46 dots that day.
        self.assertEqual(79, slides.count())
        self.assertEqual("1 / 79", self.page.evaluate(COUNT_SHOWN))
        self.assertIn("on", slides.nth(0).get_attribute("class") or "")
        self.assertEqual("false", slides.nth(0).get_attribute("aria-hidden"))

        self.page.click("#quoteNext")

        self.assertEqual("2 / 79", self.page.evaluate(COUNT_SHOWN))
        self.assertIn("on", slides.nth(1).get_attribute("class") or "")
        self.assertNotIn("on", (slides.nth(0).get_attribute("class") or "").split())
        self.assertEqual("false", slides.nth(1).get_attribute("aria-hidden"))
        self.assertEqual("true", slides.nth(0).get_attribute("aria-hidden"))


class HeadlineFirstTest(BrowserTestCase):
    """Each slide leads with the article; its quote opens on request."""

    # Hold the slides still: these tests are about what a slide shows.
    reduced_motion = "reduce"

    def setUp(self) -> None:
        super().setUp()
        self.page.add_style_tag(content="html{scroll-behavior:auto!important}")
        self.page.evaluate("document.getElementById('quoteCarousel').scrollIntoView({block:'center'})")

    def summary_text(self) -> str:
        return self.page.inner_text("#quoteCarousel .slide.on summary").strip()

    def quote_visible(self) -> bool:
        return self.page.is_visible("#quoteCarousel .slide.on blockquote")

    def test_slides_lead_with_the_headline_and_no_picture_of_the_quote(self) -> None:
        slides = self.page.evaluate(SLIDE_STATE)
        self.assertEqual([title for title, _ in SHOWN], [s["title"] for s in slides])
        for s in slides:
            with self.subTest(title=s["title"]):
                # The headline links to the article the quote cites.
                self.assertTrue(s["href"].startswith("https://"))
                self.assertEqual(s["href"], s["cite"])
                # No screenshot or quote card: the only image is the logo.
                self.assertEqual(0, s["pictures"])
                # His name and title are not repeated on every slide.
                self.assertNotIn("Kaithapuram", s["text"])
                self.assertNotIn("Software Development Engineer", s["text"])
                # Every quote starts closed.
                self.assertFalse(s["open"])
        self.assertEqual("Read my quote", self.summary_text())
        self.assertFalse(self.quote_visible())

    def test_every_quote_is_word_for_word_as_published(self) -> None:
        quotes = [s["quote"] for s in self.page.evaluate(SLIDE_STATE)]
        self.assertEqual([quote for _, quote in SHOWN], quotes)

    def test_read_my_quote_opens_and_closes_the_quote(self) -> None:
        self.page.click("#quoteCarousel .slide.on summary")
        self.assertTrue(self.quote_visible())
        self.assertEqual("Hide quote", self.summary_text())
        self.assertEqual(SHOWN[0][1], self.page.inner_text("#quoteCarousel .slide.on blockquote").strip("“” \n"))
        self.page.click("#quoteCarousel .slide.on summary")
        self.assertFalse(self.quote_visible())
        self.assertEqual("Read my quote", self.summary_text())

    def test_the_keyboard_reaches_only_the_active_slide(self) -> None:
        # Off-stage slides are inert, so Tab goes from the active slide's
        # headline to its toggle and then to the arrows, never into a
        # slide that is not showing.
        self.assertEqual(
            [False] + [True] * 78,
            self.page.evaluate("[...document.querySelectorAll('#quoteCarousel .slide')].map(s => s.inert)"),
        )
        self.page.focus("#quoteCarousel .slide.on .slide-title a")
        self.page.keyboard.press("Tab")
        self.assertEqual("SUMMARY", self.page.evaluate("document.activeElement.tagName"))
        self.assertTrue(self.page.evaluate("document.activeElement.closest('.slide').classList.contains('on')"))
        self.page.keyboard.press("Enter")
        self.assertTrue(self.quote_visible())
        self.page.keyboard.press("Enter")
        self.assertFalse(self.quote_visible())
        self.page.keyboard.press("Tab")
        self.assertEqual("quotePrev", self.page.evaluate("document.activeElement.id"))

        # The next slide becomes the only reachable one.
        self.page.click("#quoteNext")
        self.assertEqual(
            [True, False] + [True] * 77,
            self.page.evaluate("[...document.querySelectorAll('#quoteCarousel .slide')].map(s => s.inert)"),
        )

    def test_moving_on_closes_the_quote_and_the_stage_settles(self) -> None:
        closed = self.page.evaluate(TRACK_HEIGHT)
        self.page.click("#quoteCarousel .slide.on summary")
        self.assertGreater(self.page.evaluate(TRACK_HEIGHT), closed)
        self.page.click("#quoteNext")
        self.assertEqual([False] * 79, [s["open"] for s in self.page.evaluate(SLIDE_STATE)])
        self.assertEqual(closed, self.page.evaluate(TRACK_HEIGHT))
        self.page.click("#quotePrev")
        self.assertEqual("Read my quote", self.summary_text())


class QuoteHoldsTheSlideTest(BrowserTestCase):
    """With motion on, an open quote stops the carousel moving on."""

    def test_an_open_quote_holds_its_slide(self) -> None:
        self.page.add_style_tag(content="html{scroll-behavior:auto!important}")
        self.page.evaluate("document.getElementById('quoteCarousel').scrollIntoView({block:'center'})")
        self.page.click("#quoteCarousel .slide.on summary")
        # Leave the carousel, so neither hover nor focus is what holds it.
        self.page.mouse.move(2, 2)
        self.page.evaluate("document.activeElement.blur()")
        self.page.wait_for_timeout(5600)
        self.assertEqual(0, self.page.evaluate(ACTIVE))
        self.assertTrue(self.page.is_visible("#quoteCarousel .slide.on blockquote"))
        # Closed again, the carousel moves on as before.
        self.page.evaluate("document.querySelector('#quoteCarousel .slide.on details').open = false")
        self.page.wait_for_function(f"({ACTIVE}) === 1", timeout=6500)


class PrintTest(BrowserTestCase):
    """A printed page carries every quote, and printing changes nothing."""

    reduced_motion = "reduce"

    def test_every_quote_prints_and_the_page_is_restored_after(self) -> None:
        # The visitor has the first quote open before printing.
        self.page.evaluate("document.querySelector('#quoteCarousel .slide.on details').open = true")
        self.page.emulate_media(media="print")
        self.page.evaluate("window.dispatchEvent(new Event('beforeprint'))")
        printed = self.page.evaluate(
            # checkVisibility(), not the box: the content of a closed
            # <details> keeps its layout box but is not rendered.
            # visibilityProperty too: slides waiting off stage are
            # visibility:hidden on screen, and print must undo that.
            """() => [...document.querySelectorAll('#quoteCarousel .slide')].map(s => ({
                quote: s.querySelector('blockquote').checkVisibility({ visibilityProperty: true }),
                toggle: getComputedStyle(s.querySelector('summary')).display
            }))"""
        )
        self.assertEqual([{"quote": True, "toggle": "none"}] * 79, printed)
        # One after another, not stacked in the carousel's shared cell.
        overlaps = self.page.evaluate(
            """() => { const r = [...document.querySelectorAll('#quoteCarousel .slide')].map(s => s.getBoundingClientRect());
                       return r.slice(1).filter((b, i) => b.top < r[i].bottom - 1).length; }"""
        )
        self.assertEqual(0, overlaps)
        self.page.evaluate("window.dispatchEvent(new Event('afterprint'))")
        self.page.emulate_media(media="screen")
        self.assertEqual(
            [True] + [False] * 78,
            [s["open"] for s in self.page.evaluate(SLIDE_STATE)],
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
