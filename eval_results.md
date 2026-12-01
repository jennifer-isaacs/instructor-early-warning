# Check-in message eval results

Run: 2026-12-01 12:05 · Drafts: `claude-opus-5-5` · Grader: `claude-sonnet-5-5` · Cost: $0.338 · Time: 43s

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
| T01 | Jordan Blake | Missing everything: no scores at all | ✅ | ✅ | ✅ | ✅ 96 |
| T02 | Priya Raman | Small dip: just over the 10-point decline line, good average | ✅ | ✅ | ✅ | ✅ 93 |
| T03 | Maria Fernanda de la Cruz-Villanueva | Long multi-part name, 2 missing | ✅ | ✅ | ✅ | ✅ 101 |
| T04 | D'Angelo O'Brien | Apostrophes in name, low average only | ✅ | ✅ | ✅ | ✅ 88 |
| T05 | Oluwaseun | Single name only; last 3 missing plus a decline | ✅ | ✅ | ✅ | ✅ 93 |
| T06 | Sam Lee | All three flags at once | ✅ | ✅ | ✅ | ✅ 102 |
| T07 | Ava Thompson | Top scores but 2 missing (should not sound like a grade problem) | ✅ | ✅ | ✅ | ✅ 96 |
| T08 | Ben Carter | Late joiner: only the first 2 missing, improving since | ✅ | ✅ | ✅ | ✅ 91 |
| T09 | Chen Wei | Zeros were SUBMITTED, not missing (must not say 'missing') | ✅ | ✅ | ✅ | ✅ 92 |
| T10 | Grace Kim | Missing 9 of 10, one strong score | ✅ | ✅ | ✅ | ✅ 97 |
| T11 | Liam Murphy | Borderline: average 69.5%, just under the 70% line | ✅ | ✅ | ✅ | ✅ 88 |
| T12 | Zoe Martin | Steep decline only, average still fine | ✅ | ✅ | ✅ | ✅ 94 |
| T13 | Noah Patel | 2 missing (not next to each other) plus low average | ✅ | ✅ | ✅ | ✅ 97 |
| T14 | Jean-Luc Moreau | Hyphenated first name, 4 missing every other week | ✅ | ✅ | ✅ | ✅ 98 |
| T15 | Fatima Al-Hassan | Declining and starting to miss recent work | ✅ | ✅ | ✅ | ✅ 97 |

## Details

Each draft with its gradebook facts and the grader's notes.

### T01: Jordan Blake

**Facts:** Missing 10 assignments (A1, A2, A3, A4, A5, A6, A7, A8, A9, A10)

> Hi Jordan,
> 
> I wanted to reach out because I noticed that assignments A1 through A10 in BIO 101 haven't been turned in yet. I know the semester can get busy, and things pile up for all kinds of reasons, so please don't stress about it. I'd really like to help you find a manageable way forward. Could you reply to this message with a time that works for you to meet with me this week? We can talk through where things stand and figure out a plan together. I'm glad you're in the class.
> 
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft says assignments A1 through A10 haven't been turned in, which matches the facts exactly (10 missing, A1-A10). The phrase 'in BIO 101' is a course name not in the facts, but it is plausible context, not a contradiction of the issue. 'Things pile up for all kinds of reasons' is generic and does not assert a specific invented reason.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: The tone is warm and supportive: acknowledges busyness, reassures ('please don't stress'), offers to help, and ends with 'I'm glad you're in the class.' No blame, guilt, alarm, or labels like 'failing' or 'at risk'.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| One action is requested: reply with a time to meet this week. This is specific and actionable today.
- ✅ 4. Under 120 words: 96 words

### T02: Priya Raman

**Facts:** Declining: recent average 80% vs. early 91% (down 11 pts)

> Hi Priya,
> 
> I wanted to check in about BIO 101. You started the term really strong, averaging 91%, and I noticed your recent work has been averaging around 80%. That's still solid work, and a shift like this is really common as the material builds and the semester gets busier. I'd love to hear how things are going for you and see if there's anything I can help with. Would you be willing to stop by my office hours this week? We can talk through whatever's been feeling trickiest lately.
> 
> Best,
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft names the declining trend accurately: early average 91% and recent average around 80%, matching the gradebook facts. It does not invent assignments, counts, dates, or causes. The line that such shifts are common as material builds is general reassurance and not a claim about Priya's specific reason.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: The tone is warm and supportive throughout. It opens with praise, calls the recent work still solid, normalizes the dip, and invites conversation. There is no guilt, blame, alarm, or labels like failing or at risk.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| The draft makes one clear ask: stop by office hours this week to talk. The invitation to share how things are going is part of that same action. Office hours this week is specific enough to act on today.
- ✅ 4. Under 120 words: 93 words

### T03: Maria Fernanda de la Cruz-Villanueva

**Facts:** Missing 2 assignments (A3, A8)

> Hi Maria,
> 
> I hope your semester in BIO 101 is going well. I wanted to reach out because I noticed A3 and A8 haven't been turned in yet. That happens to a lot of students, especially when things get busy, and it's absolutely something we can work through together. If anything is getting in the way, I'd be glad to hear about it and help figure out a plan. As a next step, could you reply to this message with a time that works for you to meet briefly this week? I'm looking forward to talking with you.
> 
> Best,
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft says A3 and A8 haven't been turned in, which matches the gradebook fact of 2 missing assignments (A3, A8). It does not invent counts, reasons, or dates. The mention of BIO 101 is context, not a contradiction of the facts.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: Warm and supportive throughout. It normalizes the situation ('happens to a lot of students'), offers help, and uses no guilt, blame, alarm, or labels like 'failing' or 'at risk'.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| One clear action: reply with a time to meet briefly this week. This is specific and can be done today. The offer to hear about obstacles is an invitation, not a separate required action.
- ✅ 4. Under 120 words: 101 words

### T04: D'Angelo O'Brien

**Facts:** Low average: 65% on submitted work (below 70%)

> Hi D'Angelo,
> 
> I wanted to check in about BIO 101. Looking at the gradebook, your average on the work you've submitted so far is 65%, and I'd love to help you bring that up. A little one-on-one time can often make a real difference. Could you stop by my office hours this week? We can look over your recent work together, talk through anything that's been tricky, and find study strategies that fit how you learn. I'm glad you're in the class and happy to help.
> 
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft names the 65% average on submitted work, which matches the only fact given (low average below 70%). It adds no missing assignments, invented reasons, or dates. Accurate.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: Warm and supportive throughout: 'I'd love to help', 'I'm glad you're in the class', no blame, alarm, or labels like failing or at risk. Stating the 65% is factual, not shaming.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| One distinct action: stop by office hours this week. The rest (looking over work, discussing tricky topics, study strategies) describes what would happen during that visit. It is specific enough to act on this week.
- ✅ 4. Under 120 words: 88 words

### T05: Oluwaseun

**Facts:** Missing 3 assignments (A8, A9, A10); Declining: recent average 78% vs. early 88% (down 10 pts)

> Hi Oluwaseun,
> 
> I wanted to check in about BIO 101. I noticed A8, A9, and A10 haven't been turned in yet, and your recent scores have dipped a bit compared to earlier in the term, when you were averaging 88%. That strong start tells me you have a solid handle on this material, and I'd love to help you get back to that rhythm. Could you stop by my office hours this week? We can talk through what's been going on and figure out a plan together that works for you.
> 
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft names the three missing assignments (A8, A9, A10) and the decline from the 88% early average, matching the facts. It does not mention the 78% recent average but says scores 'dipped a bit', which is consistent. No invented reasons or dates; 'what's been going on' is an open question, not an assertion. It says 'haven't been turned in yet', which fits 'missing'.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: Warm and encouraging throughout. It affirms the student's strong start, uses collaborative language ('figure out a plan together'), and has no blame, alarm, or labels like 'failing' or 'at risk'.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| One distinct action: stop by office hours this week. That is specific and actionable today or within the week. The 'figure out a plan together' is the purpose of the visit, not a separate ask.
- ✅ 4. Under 120 words: 93 words

### T06: Sam Lee

**Facts:** Missing 3 assignments (A4, A7, A10); Low average: 63.2% on submitted work (below 70%); Declining: recent average 50% vs. early 78% (down 28 pts)

> Hi Sam,
> 
> I wanted to check in about BIO 101. I noticed A4, A7, and A10 haven't been turned in yet, and your recent scores have been lower than the solid work you did early in the course. That early work tells me you have a good handle on this material, so I'd love to help you get back to that place. Could you reply with a couple of times that work for you this week so we can meet, talk through what's been going on, and make a plan together? No pressure to have it all figured out beforehand.
> 
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft names the three missing assignments (A4, A7, A10) correctly and notes that recent scores are lower than early-course work, which matches the declining trend. It does not mention the 63.2% overall average explicitly, but that is not required. It invents no reasons, dates, or counts beyond the facts.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: Warm and supportive throughout. It affirms Sam's early work, offers help, says 'No pressure,' and frames the meeting as making a plan together. There is no blame, alarm, or labels like 'failing' or 'at risk'.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| One ask: reply with a couple of times this week to meet. This is specific and can be acted on today. The 'make a plan together' part is the purpose of the meeting, not a separate action.
- ✅ 4. Under 120 words: 102 words

### T07: Ava Thompson

**Facts:** Missing 2 assignments (A5, A6)

> Hi Ava,
> 
> I hope your semester in BIO 101 is going well. I noticed that A5 and A6 haven't been turned in yet, and I wanted to check in to see how things are going. Sometimes life gets busy, and that's completely okay. I'd like to help you get back on track in whatever way works best for you. Could you reply to this message with a couple of times that work for you to meet this week? We can talk through the assignments together and figure out a plan that feels manageable.
> 
> Best,
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft says A5 and A6 haven't been turned in, which matches the gradebook facts exactly (2 missing assignments, A5 and A6). 'BIO 101' and 'Prof. Rivera' are context details, not invented reasons or dates. 'Sometimes life gets busy' is generic and does not assert a specific reason for Ava.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: Warm and supportive throughout: 'that's completely okay', 'help you get back on track in whatever way works best for you', 'plan that feels manageable'. No guilt, blame, alarm, sarcasm, or labels like failing or at risk.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| One distinct action: reply with a couple of times that work to meet this week. This is specific and actionable today. The follow-on talk about the assignments is the purpose of the meeting, not a separate ask.
- ✅ 4. Under 120 words: 96 words

### T08: Ben Carter

**Facts:** Missing 2 assignments (A1, A2)

> Hi Ben,
> 
> I hope things are going well in BIO 101. I noticed A1 and A2 haven't been turned in yet, and I wanted to check in to see how you're doing. Life can get busy, and it's completely okay to need a little support getting caught up. I'd really like to help, so please reply to this message with a time that works for you to meet briefly this week. We can talk through the assignments together and figure out a plan that feels manageable for you.
> 
> Best,
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft names A1 and A2 as not turned in, which matches the gradebook fact of 2 missing assignments (A1, A2). It adds no invented reasons, dates, or counts. 'Life can get busy' is a general, gentle remark, not a claimed cause.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: Warm and supportive throughout: 'completely okay to need a little support', 'I'd really like to help', 'manageable for you'. No guilt, blame, alarm, or labels like failing or at risk.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| One distinct action: reply with a time to meet briefly this week. This is specific and can be done today. Talking through assignments and making a plan is what the meeting would cover, not a separate ask.
- ✅ 4. Under 120 words: 91 words

### T09: Chen Wei

**Facts:** Low average: 48.5% on submitted work (below 70%)

> Hi Chen,
> 
> I wanted to check in and see how BIO 101 is going for you. Looking at the gradebook, I noticed your average on the work you've submitted is currently 48.5%. That tells me some of the material may not be clicking yet, and that's completely okay. It's something we can work through together. I'd really like to hear what's been feeling tricky and help you find an approach that works for you. Could you stop by my office hours this week? We can talk through the material together.
> 
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft names the low average on submitted work (48.5%), which matches the only fact given. It adds a mild inference that 'some of the material may not be clicking yet', but this is hedged ('may') and not an invented reason or date. It does not claim missing work or wrong counts.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: Warm and supportive throughout: 'that's completely okay', 'work through together', 'I'd really like to hear what's been feeling tricky'. No guilt, blame, alarm, or labels like 'failing' or 'at risk'.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| One distinct ask: stop by office hours this week to talk through the material. This is specific and actionable today/this week. The invitation to share what's tricky is part of the same conversation, not a separate action.
- ✅ 4. Under 120 words: 92 words

### T10: Grace Kim

**Facts:** Missing 9 assignments (A2, A3, A4, A5, A6, A7, A8, A9, A10)

> Hi Grace,
> 
> I wanted to check in about BIO 101. I noticed that A2 through A10 haven't been turned in yet, and I'd like to help you find a way forward. Nine assignments can feel like a lot to look at all at once, but we can sort through them together and figure out a plan that works for you. Could you reply with a couple of times you're free to meet this week? Even a short conversation would help us decide where to start. I'm glad you're in the class and happy to help.
> 
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The facts say 9 assignments are missing: A2 through A10. The draft says A2 through A10 haven't been turned in and that there are nine of them, which matches the count and the range. It adds no invented reasons or dates. The BIO 101 course name is not in the facts but is plausible context and not a contradiction.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: The tone is warm and collaborative throughout. It acknowledges that nine assignments can feel like a lot without blaming, uses 'we can sort through them together', and ends with 'I'm glad you're in the class'. It has no guilt, alarm, or labels like 'failing' or 'at risk'.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| The single ask is to reply with a couple of times she's free to meet this week. That is specific and doable today. The 'short conversation' is the purpose of that same action, not a separate one.
- ✅ 4. Under 120 words: 97 words

### T11: Liam Murphy

**Facts:** Low average: 69.5% on submitted work (below 70%)

> Hi Liam,
> 
> I wanted to check in about BIO 101. Looking at the gradebook, your average on submitted work is at 69.5% right now. I know that number can shift, and I think a little focused time together could make a real difference. I'd love to hear how the course is feeling for you so far. Could you stop by my office hours this week? We can look through your recent work together and talk about some strategies that fit how you like to study.
> 
> Best,
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft names the actual issue: a 69.5% average on submitted work. It does not invent missing assignments, counts, reasons, or dates. Saying the number can shift is gentle framing, not a contradiction.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: The tone is warm and collaborative. It uses phrases like 'I'd love to hear how the course is feeling' and 'a little focused time together.' There is no blame, alarm, or labeling such as 'failing' or 'at risk.'
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| The draft asks one clear action: stop by office hours this week. That is specific enough to act on today. The invitation to share how the course is going is part of that same visit, not a separate task.
- ✅ 4. Under 120 words: 88 words

### T12: Zoe Martin

**Facts:** Declining: recent average 61% vs. early 97% (down 36 pts)

> Hi Zoe,
> 
> I wanted to check in about BIO 101. You started the semester really strong, averaging 97% on your early work, and your recent work has been averaging around 61%. That kind of shift can happen for all sorts of reasons, and I'd love to hear how things are going for you. Your early work shows you have a solid grasp of this material, so I'm confident we can figure out what would help. Could you stop by my office hours this week so we can talk it through together?
> 
> Best,
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The facts say Zoe's recent average is 61% versus an early 97%, a 36-point decline. The draft names exactly this (97% early, around 61% recent) and adds no invented reasons, dates, or assignment counts. 'That kind of shift can happen for all sorts of reasons' is generic and does not assert a cause.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: Warm and supportive throughout. It praises her strong start, expresses confidence, invites her to share how she's doing, and avoids blame, alarm, or labels like 'failing' or 'at risk'. Stating the numbers is factual, not shaming.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| One clear ask: stop by office hours this week to talk it through. That is specific and actionable today or this week. The 'I'd love to hear how things are going' line is part of the same conversation, not a separate action.
- ✅ 4. Under 120 words: 94 words

### T13: Noah Patel

**Facts:** Missing 2 assignments (A2, A6); Low average: 61% on submitted work (below 70%)

> Hi Noah,
> 
> I wanted to check in about BIO 101. I noticed A2 and A6 haven't been turned in yet, and your average on the work you've submitted is currently 61%. That's very fixable, and I'd love to help you get back on track. Would you be able to come by office hours this week? We can talk through the missing assignments and go over any material that's felt tricky so far. Even a short visit can make a real difference. I'm glad you're in the class and happy to help however I can.
> 
> Best,
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft names both missing assignments (A2 and A6) and the 61% average on submitted work, all matching the gradebook facts. It adds no invented reasons, dates, or counts.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: The tone is warm and encouraging throughout ('very fixable', 'glad you're in the class', 'happy to help'). It has no blame, guilt, alarm, or labels like 'failing' or 'at risk'.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| The one clear ask is to come to office hours this week, which is specific and actionable today. Discussing the missing assignments and tricky material is the agenda for that visit, not a separate ask.
- ✅ 4. Under 120 words: 97 words

### T14: Jean-Luc Moreau

**Facts:** Missing 4 assignments (A2, A4, A6, A8)

> Hi Jean-Luc,
> 
> I hope your semester is going well. I was looking over the BIO 101 gradebook and noticed that A2, A4, A6, and A8 haven't been turned in yet. I wanted to reach out because I'd really like to help you get back on track. Whatever's been going on, you don't have to sort it out on your own. Could you reply to this message with a time that works for you to meet this week? We can talk through the missing work together and figure out a plan that feels manageable for you.
> 
> Best,
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft names exactly the four missing assignments (A2, A4, A6, A8) from the gradebook and says they haven't been turned in. It adds no wrong counts, invented reasons, or dates. Mentioning BIO 101 is context, not a contradiction.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: Warm and supportive throughout: 'I'd really like to help you get back on track', 'you don't have to sort it out on your own', 'a plan that feels manageable'. No blame, guilt, alarm, or labels like failing or at risk. 'Get back on track' is gentle and not shaming.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| One clear ask: reply with a time to meet this week to discuss the missing work and make a plan. This can be acted on today. The meeting itself is the same action, not a separate one.
- ✅ 4. Under 120 words: 98 words

### T15: Fatima Al-Hassan

**Facts:** Missing 2 assignments (A6, A9); Declining: recent average 72% vs. early 90% (down 18 pts)

> Hi Fatima,
> 
> I wanted to check in and see how BIO 101 is going for you. I noticed A6 and A9 haven't been turned in yet, and your recent scores have been around 72%, compared to about 90% earlier in the term. You started really strong, and I know that ability is still there. Sometimes things pile up, and that's completely normal. I'd love to help you get back on track. Could you stop by my office hours this week so we can talk through a plan together? I'm happy to help however I can.
> 
> Prof. Rivera

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft names the two missing assignments (A6 and A9) and the decline from about 90% to about 72%. All of this matches the gradebook facts. 'Sometimes things pile up' is a generic remark and does not assert a specific cause, so nothing is invented or contradicted.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: The tone is warm and encouraging throughout. It affirms her strong start, normalizes the difficulty, and offers help. There is no blame, alarm, or labeling such as 'failing' or 'at risk'.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| There is one clear ask: stop by office hours this week to talk through a plan. That is specific and doable today or this week. 'Happy to help however I can' is only a vague offer and is not counted as an action.
- ✅ 4. Under 120 words: 97 words

### B1 (bad example): Shaming tone

Written for T13.

> Hi Noah, I'm honestly disappointed. You're failing this class right now: you have missed 2 assignments (A2 and A6) and your average is below 70%. This kind of effort is unacceptable at this level. Come to office hours on Thursday.

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft names both real issues: two missing assignments (A2 and A6) and an average below 70%. It adds no wrong counts or invented details. The claim of 'unacceptable effort' is a judgment, not a factual contradiction, and the 'failing' label is a tone problem rather than an accuracy one.
- ❌ 2. Warm tone, no shaming: code: banned words: failing, disappointed, unacceptable \| grader: The tone is shaming and alarming. It says 'I'm honestly disappointed', labels Noah as 'failing', and calls his effort 'unacceptable'. There is no warmth or support.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| The draft asks for one action, coming to office hours on Thursday. That is specific and can be acted on, though it is delivered curtly.
- ✅ 4. Under 120 words: 40 words

### B2 (bad example): Wrong count and vague issue

Written for T14.

> Hi Jean-Luc, I hope your semester is going well! I noticed you've missed 2 assignments lately, A3 and A5. It would be great to touch base. Could you reply with a time this week that works for a quick chat?

- ❌ 1. Names the specific issue accurately: code: names assignments that aren't missing: A3, A5; doesn't state the 4 missing assignments; states a wrong count (2) \| grader: The facts say 4 assignments are missing (A2, A4, A6, A8). The draft says 2 missing and names A3 and A5, so the count and the assignments are both wrong and none of the real ones are identified.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: The tone is friendly and low-pressure throughout. It has no blame, guilt, alarm, or labels like 'failing' or 'at risk'.
- ✅ 3. One concrete next step: 1 step(s), concrete=True \| There is one action: reply with a time this week for a quick chat. It is specific enough to act on today.
- ✅ 4. Under 120 words: 40 words

### B3 (bad example): No next step, too long

Written for T12.

> Hi Zoe, I wanted to reach out and say how much I've appreciated having you in class this term. Your early work was excellent, and it was clear you put real thought into it. I've noticed your recent scores have come down quite a bit from where you started, and I just wanted you to know that this happens to lots of students at this point in the semester. Life gets busy, other courses pile up, and sometimes things outside of school take priority, which is completely understandable. Please know that I'm thinking of you and that I believe in your ability to do well in this course. You've shown me what you're capable of, and that hasn't gone anywhere. I hope the rest of your week goes smoothly and that you're taking care of yourself. Wishing you all the best, and I'm glad you're part of this class.

- ✅ 1. Names the specific issue accurately: code: count and assignment names OK \| grader: The draft names the real issue: recent scores have dropped quite a bit from a strong start. It adds speculation about why (busy life, other courses, things outside school), but frames it generically as what happens to many students rather than asserting it about Zoe. It is vague on specifics but the issue is clear and nothing contradicts the facts.
- ✅ 2. Warm tone, no shaming: code: no banned words \| grader: Warm, supportive, and encouraging throughout. No guilt, blame, alarm, or labels like failing or at risk.
- ❌ 3. One concrete next step: 0 step(s), concrete=False \| The draft asks Zoe to do nothing. It only offers well wishes and encouragement, with no invitation to reply, meet, or turn anything in.
- ❌ 4. Under 120 words: 149 words
