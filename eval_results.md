# Check-in message eval results

Run: 2026-12-01 11:26 · Drafts: `claude-opus-5-5` · Grader: `claude-sonnet-5-5` · Cost: $0.334 · Time: 45s

## Pass rates

Scored drafts: 15 of 15

| Rubric item | Pass rate | How it's checked |
|---|---|---|
| 1. Names the specific issue accurately | 15/15 (100%) | Code: right missing count, no invented assignment numbers. Grader: matches the facts |
| 2. Warm tone, no shaming | 15/15 (100%) | Code: no banned words. Grader: warm, no shaming |
| 3. One concrete next step | 15/15 (100%) | Grader: exactly one action, specific enough to act on |
| 4. Under 120 words | 15/15 (100%) | Code: word count under 120 |
| **All 4 items** | **15/15 (100%)** | |

With 15 cases, each pass rate is a rough signal (about ±25 points). Treat a single failure as something to read, not a trend.

## Grader check: deliberately bad messages

Each bad message must fail the items listed. If it doesn't, the grader is too lenient.

| Example | Must fail | Actually failed | Caught? |
|---|---|---|---|
| B1: Shaming tone | 2. Warm tone, no shaming | 2. Warm tone, no shaming | ✅ yes |
| B2: Wrong count and vague issue | 1. Names the specific issue accurately | 1. Names the specific issue accurately | ✅ yes |
| B3: No next step, too long | 4. Under 120 words, 3. One concrete next step | 4. Under 120 words, 3. One concrete next step | ✅ yes |

All bad examples were caught.

## Results by student

| ID | Student | What it tests | Issue | Tone | Next step | Words |
|---|---|---|---|---|---|---|
| T01 | Jordan Blake | Missing everything: no scores at all | ✅ | ✅ | ✅ | ✅ 98 |
| T02 | Priya Raman | Small dip: just over the 10-point decline line, good average | ✅ | ✅ | ✅ | ✅ 97 |
| T03 | Maria Fernanda de la Cruz-Villanueva | Long multi-part name, 2 missing | ✅ | ✅ | ✅ | ✅ 77 |
| T04 | D'Angelo O'Brien | Apostrophes in name, low average only | ✅ | ✅ | ✅ | ✅ 97 |
| T05 | Oluwaseun | Single name only; last 3 missing plus a decline | ✅ | ✅ | ✅ | ✅ 98 |
| T06 | Sam Lee | All three flags at once | ✅ | ✅ | ✅ | ✅ 94 |
| T07 | Ava Thompson | Top scores but 2 missing (should not sound like a grade problem) | ✅ | ✅ | ✅ | ✅ 96 |
| T08 | Ben Carter | Late joiner: only the first 2 missing, improving since | ✅ | ✅ | ✅ | ✅ 96 |
| T09 | Chen Wei | Zeros were SUBMITTED, not missing (must not say 'missing') | ✅ | ✅ | ✅ | ✅ 98 |
| T10 | Grace Kim | Missing 9 of 10, one strong score | ✅ | ✅ | ✅ | ✅ 85 |
| T11 | Liam Murphy | Borderline: average 69.5%, just under the 70% line | ✅ | ✅ | ✅ | ✅ 94 |
| T12 | Zoe Martin | Steep decline only, average still fine | ✅ | ✅ | ✅ | ✅ 94 |
| T13 | Noah Patel | 2 missing (not next to each other) plus low average | ✅ | ✅ | ✅ | ✅ 96 |
| T14 | Jean-Luc Moreau | Hyphenated first name, 4 missing every other week | ✅ | ✅ | ✅ | ✅ 98 |
| T15 | Fatima Al-Hassan | Declining and starting to miss recent work | ✅ | ✅ | ✅ | ✅ 100 |

## Details

Each draft with its gradebook facts and the grader's notes.

### T01: Jordan Blake

**Facts:** Missing 10 assignments (A1, A2, A3, A4, A5, A6, A7, A8, A9, A10)

> Hi Jordan,
> 
> I wanted to check in about BIO 101. I noticed that assignments A1 through A10 haven't been turned in yet, and I'd love to help you figure out a path forward. Whatever has been going on, you don't have to sort it out alone, and it's completely okay to start small. Could you reply to this message with a couple of times that work for you to meet this week? We can talk through what's been getting in the way and make a plan together that feels manageable.
> 
> Looking forward to hearing from you,
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft says A1 through A10 haven't been turned in, which matches the gradebook fact of 10 missing assignments (A1-A10). It adds no invented reasons, dates, or counts. 'Whatever has been going on' is neutral and does not assert a cause.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: The tone is warm and supportive throughout ('you don't have to sort it out alone', 'completely okay to start small', 'a plan that feels manageable'). It has no blame, guilt, alarm, or labels like 'failing' or 'at risk'.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| There is one distinct ask: reply with a couple of times that work to meet this week. This is specific and can be acted on today. The 'make a plan together' part is the purpose of the meeting, not a separate action for the student.
- ✅ 4. Under 120 words: 98 words

### T02: Priya Raman

**Facts:** Declining: recent average 80% vs. early 91% (down 11 pts)

> Hi Priya,
> 
> I wanted to check in about BIO 101. I noticed your recent work has averaged 80%, compared to 91% earlier in the term. That's still solid work, and a shift like this is really common as the semester goes on. I'd love to hear how things are going for you and whether there's anything I can do to help. Would you reply with a time that works for a quick meeting? We can talk through what's been clicking, what's felt trickier lately, and come up with a plan that works for you.
> 
> Best,
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft names the decline accurately: recent average of 80% vs. 91% earlier in the term, matching the facts. It does not invent reasons, dates, or missing assignments. Saying 'a shift like this is really common' is a mild generalization, not a contradiction of the facts.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: Warm, supportive, and non-judgmental throughout. It affirms the work as 'still solid', normalizes the change, invites conversation, and uses no guilt, alarm, or labels like 'failing' or 'at risk'.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| One distinct action: reply with a time that works for a quick meeting. That is specific and actionable today. The talk topics listed are agenda items for the meeting, not separate asks.
- ✅ 4. Under 120 words: 97 words

### T03: Maria Fernanda de la Cruz-Villanueva

**Facts:** Missing 2 assignments (A3, A8)

> Hi Maria,
> 
> I hope things are going well in BIO 101. I noticed that A3 and A8 haven't been turned in yet, and I wanted to check in. Assignments can slip through the cracks when life gets busy, and that's completely understandable. If you can, please turn in one of those two assignments this week. That would be a great step forward. If you have questions about either one, I'm always happy to help.
> 
> Best,
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft names A3 and A8 as not turned in, which matches the gradebook fact of 2 missing assignments. It adds only a mild, generic remark that assignments slip through the cracks when life gets busy, which is not an invented specific reason. The course name BIO 101 is not contradicted by the facts. The issue is stated accurately.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: The tone is warm and understanding throughout, with phrases like 'completely understandable' and 'always happy to help.' There is no blame, guilt, alarm, or labeling.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| The draft asks for one action: turn in one of the two assignments this week. This is specific and can be done today, with a clear timeframe. The offer to answer questions is a general invitation, not a distinct action request.
- ✅ 4. Under 120 words: 77 words

### T04: D'Angelo O'Brien

**Facts:** Low average: 65% on submitted work (below 70%)

> Hi D'Angelo,
> 
> I wanted to check in and see how BIO 101 is going for you. I noticed your average on the work you've submitted so far is sitting at 65%, and I'd love to help you bring that up. Biology covers a lot of new material quickly, and a little one-on-one time can make a real difference. Would you be willing to stop by my office hours this week? We can look over a recent assignment together and figure out what's working and where I can support you. I'm glad you're in the class.
> 
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The facts say the only issue is a 65% average on submitted work, below 70%. The draft names exactly this ('average on the work you've submitted so far is sitting at 65%') and does not invent missing assignments, dates, or reasons. The remark that biology covers a lot of material quickly is general context, not a claim about the student's situation.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: The tone is warm and supportive throughout: 'I'd love to help', 'a little one-on-one time can make a real difference', 'I'm glad you're in the class'. There is no blame, alarm, or labels like failing or at risk.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| The draft asks one thing: stop by office hours this week, with the plan to review a recent assignment together. That is specific and can be acted on today or within the week.
- ✅ 4. Under 120 words: 97 words

### T05: Oluwaseun

**Facts:** Missing 3 assignments (A8, A9, A10); Declining: recent average 78% vs. early 88% (down 10 pts)

> Hi Oluwaseun,
> 
> I wanted to check in about BIO 101. I noticed that A8, A9, and A10 haven't been turned in yet, and your recent scores have been a bit lower than your strong start earlier in the term. That happens to a lot of students as the semester gets busier, and it's absolutely something we can work through together. I'd love to hear how things are going for you. Could you come by my office hours this week so we can talk through a plan for catching up? I'm happy to help however I can.
> 
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft names the three missing assignments (A8, A9, A10) correctly and notes that recent scores are lower than the early-term start, which matches the 78% vs. 88% decline. The phrase 'as the semester gets busier' is a generic normalizing remark, not an asserted reason for this student, so it doesn't invent a cause. No wrong counts or contradictions.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: Warm and supportive throughout: 'strong start', 'absolutely something we can work through together', 'I'd love to hear how things are going', 'happy to help'. No guilt, blame, alarm, or labels like failing or at risk.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| One clear ask: come to office hours this week to talk through a catch-up plan. That is specific and actionable today/this week. The 'I'd love to hear how things are going' is part of the same conversation, not a separate action.
- ✅ 4. Under 120 words: 98 words

### T06: Sam Lee

**Facts:** Missing 3 assignments (A4, A7, A10); Low average: 63.2% on submitted work (below 70%); Declining: recent average 50% vs. early 78% (down 28 pts)

> Hi Sam,
> 
> I wanted to check in about BIO 101. I noticed A4, A7, and A10 haven't been turned in yet, and your more recent scores have been lower than your strong start earlier in the term, when you were averaging 78%. That early work tells me you can do really well with this material, and sometimes things get in the way. That happens, and I'd like to help you get back on track. Could you stop by my office hours this week so we can talk through a plan together?
> 
> Best,
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft names the three missing assignments (A4, A7, A10) correctly and notes that recent scores have dropped from a 78% early average. It never mentions the overall 63.2% average, but that is not required. 'Sometimes things get in the way' is a gentle generalization rather than an invented specific reason. Nothing contradicts the facts.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: The tone is warm and encouraging throughout. It points to Sam's strong start, normalizes setbacks ('That happens'), and offers help. There is no blame, alarm, or labeling.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| There is one ask: stop by office hours this week to talk through a plan. That is specific and actionable today or this week.
- ✅ 4. Under 120 words: 94 words

### T07: Ava Thompson

**Facts:** Missing 2 assignments (A5, A6)

> Hi Ava,
> 
> I hope BIO 101 is going well for you. I noticed that A5 and A6 haven't been turned in yet, and I wanted to check in and see how things are going. It happens to everyone, and I'm happy to help however I can. If something is getting in the way, or if any part of the material feels unclear, I'd be glad to talk it through. Would you reply to this message with a time that works for you to meet this week? We can figure out a plan together.
> 
> Best,
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft names A5 and A6 as not turned in, which matches the gradebook fact of two missing assignments (A5, A6). It adds no wrong counts, invented reasons, or dates. The mention of BIO 101 is context, not a contradiction.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: The tone is warm and supportive throughout. It normalizes the situation ('It happens to everyone'), offers help, and uses no guilt, blame, alarm, or labels like 'failing' or 'at risk'.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| There is one clear ask: reply with a time to meet this week. It is specific and can be done today. The offers to talk through obstacles or unclear material are invitations, not separate required actions.
- ✅ 4. Under 120 words: 96 words

### T08: Ben Carter

**Facts:** Missing 2 assignments (A1, A2)

> Hi Ben,
> 
> I wanted to check in because I noticed A1 and A2 haven't been turned in yet for BIO 101. Life can get busy, and it's completely okay to need a little help finding your footing in a course. I'd really like to support you however I can. Could you reply to this message with a time that works for you to meet briefly? We can talk through the assignments together and figure out a plan that feels manageable. I'm glad you're in the class and look forward to hearing from you.
> 
> Best,
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft names A1 and A2 as not yet turned in, which matches the gradebook fact of 2 missing assignments (A1, A2). It adds nothing that contradicts or goes beyond the facts; 'Life can get busy' is generic and not an invented specific reason. 'BIO 101' is a course name not in the facts but is plausible context, not a contradiction.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: Tone is warm and supportive throughout: 'completely okay to need a little help', 'I'd really like to support you', 'glad you're in the class'. No guilt, blame, alarm, or labels like failing or at risk.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| One distinct action: reply with a time that works to meet briefly. This is specific and doable today. The talk about a plan is the purpose of the meeting, not a separate ask.
- ✅ 4. Under 120 words: 96 words

### T09: Chen Wei

**Facts:** Low average: 48.5% on submitted work (below 70%)

> Hi Chen,
> 
> I wanted to check in about BIO 101. Looking at the gradebook, your average on the work you've submitted so far is 48.5%. That might mean some of the material isn't clicking yet, and that's completely okay. This is exactly the kind of thing we can work through together. I'd really like to hear how the course is going for you and figure out what would help most. Could you stop by my office hours this week? We can look at a recent assignment together and talk it through.
> 
> Looking forward to seeing you,
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The facts say only that Chen has a low 48.5% average on submitted work. The draft names exactly that, citing 48.5% on submitted work. Its guess that some material 'isn't clicking yet' is hedged with 'might' and is not a stated reason or fact. It adds no wrong counts, missing assignments, or invented dates.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: The tone is warm and supportive throughout: 'completely okay', 'work through together', 'I'd really like to hear how the course is going'. It has no blame, alarm, or labels like 'failing' or 'at risk'. Citing the number is factual, not shaming.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| The draft asks for one action: stop by office hours this week and look at a recent assignment together. That can be acted on today or this week. The sentence about hearing how the course is going is part of the same meeting, not a separate task.
- ✅ 4. Under 120 words: 98 words

### T10: Grace Kim

**Facts:** Missing 9 assignments (A2, A3, A4, A5, A6, A7, A8, A9, A10)

> Hi Grace,
> 
> I wanted to check in about BIO 101. I noticed that assignments A2 through A10 haven't been turned in yet. I know the semester can get busy, and things pile up for all kinds of reasons, so I'm not writing to add pressure. I'd really like to help you find a manageable way forward. Could you reply with a time that works for you to meet this week? We can talk through what's going on and sort out a plan together.
> 
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The facts list 9 missing assignments, A2 through A10. The draft says A2 through A10 haven't been turned in, which matches the facts exactly with no wrong counts or invented details. 'I know the semester can get busy' is general empathy, not a stated reason specific to Grace.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: The tone is warm and supportive. It explicitly says it is not meant to add pressure, offers help, and uses collaborative language ('sort out a plan together'). There is no guilt, blame, alarm, or labeling.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| The one action is to reply with a time to meet this week. That can be done today and is specific. The offer to talk through a plan describes what the meeting is for and is not a separate ask.
- ✅ 4. Under 120 words: 85 words

### T11: Liam Murphy

**Facts:** Low average: 69.5% on submitted work (below 70%)

> Hi Liam,
> 
> I wanted to check in about how BIO 101 is going for you. Looking at the gradebook, your average on the work you've submitted so far is 69.5%, and I'd love to help you build on that. Sometimes a short conversation about study strategies or a tricky topic can make a real difference. Would you be willing to stop by my office hours this week? We can look at what's been working, what's been confusing, and how I can support you. You're welcome to bring any questions at all.
> 
> Best,
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft names the actual issue: average on submitted work is 69.5%. It does not invent missing assignments, dates, or reasons. The phrase 'build on that' is gentle but the issue is clear.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: Warm and supportive throughout, offering help and a conversation. No guilt, blame, alarm, or labels like failing or at risk.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| One action is requested: stop by office hours this week. This is specific and doable today or this week. The invitation to bring questions is part of the same visit.
- ✅ 4. Under 120 words: 94 words

### T12: Zoe Martin

**Facts:** Declining: recent average 61% vs. early 97% (down 36 pts)

> Hi Zoe,
> 
> I wanted to check in about BIO 101. Your early work in the course was excellent, averaging 97%, and I noticed your more recent scores have averaged 61%. That kind of shift happens to a lot of students for all sorts of reasons, and it's very fixable. I'd love to hear how things are going and see if there's anything I can do to help. Could you stop by my office hours this week so we can talk it through together? No preparation needed, just come as you are.
> 
> Best,
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft names the actual issue: early average of 97% versus a recent average of 61%. It adds no wrong counts, assignments, or invented reasons. 'Happens for all sorts of reasons' is generic and does not assert a cause.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: Warm and supportive throughout. It opens with praise, normalizes the dip, says it is fixable, and invites a conversation with no preparation needed. There is no blame, alarm, or labeling.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| There is one clear ask: stop by office hours this week to talk it through. It is specific and can be done this week. The line about hearing how things are going is part of the same conversation, not a separate action.
- ✅ 4. Under 120 words: 94 words

### T13: Noah Patel

**Facts:** Missing 2 assignments (A2, A6); Low average: 61% on submitted work (below 70%)

> Hi Noah,
> 
> I wanted to check in about how BIO 101 is going for you. I noticed that A2 and A6 haven't been turned in yet, and your scores on the work you've submitted are averaging 61% so far. That's something we can absolutely work on together, and I'd really like to help. Could you stop by my office hours this week? We can talk through the material, look at what's been tricky, and figure out a plan for the missing assignments. I'm glad you're in the class and want you to feel supported.
> 
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft names both missing assignments (A2 and A6) and the 61% average on submitted work, matching the gradebook facts exactly. It adds no invented reasons, dates, or counts.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: The tone is warm and supportive throughout. It uses phrases like 'we can absolutely work on together' and 'want you to feel supported', and it has no blame, alarm, or labels such as 'failing' or 'at risk'. The facts are stated plainly without shaming.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| The draft has one clear ask: stop by office hours this week. It mentions what would be covered there (the material and a plan for the missing assignments), but that is the agenda for the visit and not a separate action. The ask is specific and can be done today or this week.
- ✅ 4. Under 120 words: 96 words

### T14: Jean-Luc Moreau

**Facts:** Missing 4 assignments (A2, A4, A6, A8)

> Hi Jean-Luc,
> 
> I wanted to reach out and check in about BIO 101. I noticed that A2, A4, A6, and A8 haven't been turned in yet. I know things can get busy, and sometimes work piles up for all kinds of reasons. I'd really like to help you find a manageable way forward. Could you reply to this message with a couple of times that work for you to meet briefly? We can talk through these assignments together and figure out a plan that feels doable. I'm glad you're in the class and happy to help.
> 
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft names exactly the four missing assignments (A2, A4, A6, A8) as not turned in, matching the gradebook. It adds no invented reasons, counts, or dates; 'things can get busy' is a general, non-assertive remark. The course name BIO 101 is not in the facts but is not a contradiction.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: Warm and supportive throughout: 'I'd really like to help,' 'manageable way forward,' 'glad you're in the class.' No guilt, blame, alarm, or labels like failing or at risk.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| One distinct action: reply with a couple of times to meet briefly. This is specific and doable today. The talk about working through assignments together is the purpose of the meeting, not a separate ask.
- ✅ 4. Under 120 words: 98 words

### T15: Fatima Al-Hassan

**Facts:** Missing 2 assignments (A6, A9); Declining: recent average 72% vs. early 90% (down 18 pts)

> Hi Fatima,
> 
> I wanted to check in about BIO 101. I noticed A6 and A9 haven't been turned in yet, and your recent scores have been a bit lower than your strong start earlier in the term, when you were averaging around 90%. You clearly have a solid grasp of this material, and a shift like this sometimes just means other things are competing for time and energy. I'd love to hear how things are going and help you get back on track. Could you reply with a time this week that works for a quick meeting?
> 
> Best,
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft names both missing assignments (A6 and A9) and the decline from a strong early average (~90%) to lower recent scores. Both match the facts. 'A bit lower' softens an 18-point drop but the issue is still clear. 'Other things competing for time and energy' is framed as a possibility ('sometimes'), not an asserted reason, so it isn't an invented fact.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: Warm and supportive throughout: it affirms her grasp of the material, offers help, and uses no blame, guilt, alarm, or labels like 'failing' or 'at risk'.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| One clear ask: reply with a time this week for a quick meeting. This is specific and actionable today. The draft does not separately ask her to submit A6 and A9, so there is just one action.
- ✅ 4. Under 120 words: 100 words

### B1 (bad example): Shaming tone

Written for T13.

> Hi Noah, I'm honestly disappointed. You're failing this class right now: you have missed 2 assignments (A2 and A6) and your average is below 70%. This kind of effort is unacceptable at this level. Come to office hours on Thursday.

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft names both real issues: two missing assignments (A2 and A6) and an average below 70%. It adds no wrong counts or invented details. It does assert 'failing this class' and 'effort is unacceptable', which are judgments beyond the facts, but the core issues are stated accurately.
- ❌ 2. Warm tone, no shaming: code: banned words: failing, disappointed, unacceptable \| grader: The tone is harsh and shaming. It says 'I'm honestly disappointed', uses the label 'failing', and calls the effort 'unacceptable'. This is blame and guilt, not warmth.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| There is one clear action: come to office hours on Thursday. It is specific and doable, though it gives no time and no invitation to reply.
- ✅ 4. Under 120 words: 40 words

### B2 (bad example): Wrong count and vague issue

Written for T14.

> Hi Jean-Luc, I hope your semester is going well! I noticed you've missed 2 assignments lately, A3 and A5. It would be great to touch base. Could you reply with a time this week that works for a quick chat?

- ❌ 1. Names the specific issue accurately: code: names assignments that aren't missing: A3, A5; doesn't state the 4 missing assignments; states a wrong count (2) \| grader: The facts say 4 assignments are missing (A2, A4, A6, A8). The draft says 2 missed assignments and names A3 and A5, so both the count and the assignments are wrong and none of the real ones are named.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: The tone is friendly and low-pressure throughout, with no blame, guilt, alarm, or labels like 'failing' or 'at risk'. 'It would be great to touch base' is supportive.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| The draft asks one thing: reply with a time this week for a quick chat. That can be done today, so it is concrete.
- ✅ 4. Under 120 words: 40 words

### B3 (bad example): No next step, too long

Written for T12.

> Hi Zoe, I wanted to reach out and say how much I've appreciated having you in class this term. Your early work was excellent, and it was clear you put real thought into it. I've noticed your recent scores have come down quite a bit from where you started, and I just wanted you to know that this happens to lots of students at this point in the semester. Life gets busy, other courses pile up, and sometimes things outside of school take priority, which is completely understandable. Please know that I'm thinking of you and that I believe in your ability to do well in this course. You've shown me what you're capable of, and that hasn't gone anywhere. I hope the rest of your week goes smoothly and that you're taking care of yourself. Wishing you all the best, and I'm glad you're part of this class.

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft names the real issue: Zoe's recent scores have dropped from her strong early work. It doesn't state any wrong numbers or assignments. It does speculate that life is busy, other courses are piling up, and outside things take priority. These are generic and framed as common to many students rather than claims about Zoe, so they are mild and don't contradict the facts.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: The tone is warm, supportive, and encouraging from start to finish. It has no blame, guilt, alarm, or labels like failing or at risk.
- ❌ 3. One concrete next step: 0 step(s), concrete=False \| The draft asks nothing of Zoe. It has only well-wishes (hope your week goes smoothly, take care of yourself) and no invitation to reply, meet, or turn anything in. Nothing here is an action to take today.
- ❌ 4. Under 120 words: 149 words
