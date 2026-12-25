# Self-consistency

## Concept

One chain of thought can go wrong at any step. **Self-consistency** asks the same question several times, lets each reply take its own route, and keeps the answer that most of them reach.

```text
              ┌─► route 1 ─► 15 ┐
question ─────┼─► route 2 ─► 17 ├─► vote ─► 15  (2 of 3 agree)
              └─► route 3 ─► 15 ┘
```

The idea: there are many ways to be wrong, and they scatter. Correct routes tend to meet at the same answer.

## Theory

**Where it comes from.** [Self-Consistency Improves Chain of Thought Reasoning in Language Models](https://arxiv.org/abs/2203.11171) replaces one greedy chain of thought with several sampled ones and a vote. It reports a gain of 17.9 percentage points on GSM8K, a well-known set of school maths problems.

**It needs variety.** At temperature 0 the model takes its top token every time, so five replies are one reply repeated. This lesson uses 0.7: enough to take different routes, and not so much that the text falls apart.

**Vote on answers, not text.** Two replies with different working and the same answer agree. That is why lesson 4's fixed `Answer:` line matters: it turns five long texts into five numbers you can count.

**The maths of a vote.** Suppose each reply is right with chance p, and replies do not influence each other. The chance that more than half are right is a sum from the binomial distribution, the maths of repeated yes-or-no trials:

| Each reply is right | 1 reply | 5 replies | 15 replies |
|---|---|---|---|
| 60% | 60% | 68% | 79% |
| 40% | 40% | 32% | 21% |

Read the second row twice. **Voting strengthens whatever the model tends to do.** If it is usually right, votes help. If it is usually wrong in the same way, votes make the wrong answer look certain.

Real results differ from the table for two reasons. Replies come from the same model and prompt, so they share the same misunderstandings and are not independent. In the other direction, wrong answers are often all different, so the right one can win with less than half the votes.

**Agreement is a signal.** Five out of five is worth more trust than two out of five. You can use a low agreement to send a question to a person. It is a signal, not a probability of being right: a shared misunderstanding also gives five out of five.

**Ties and unreadable replies.** A tie means that the method has no answer, so it says so. A reply with no answer line cannot win, but it still counts in the total. Leaving it out would make two readable replies out of five look like full agreement.

**The price.** Five replies take about five times the work. Keep it for questions where a mistake costs more than the wait. It also needs answers that can be compared exactly: a number or a label works, an essay does not.

## Check questions

```question
id: temperature-for-voting
prompt: Why does self-consistency use a temperature above 0?
options:
  - It makes each reply more accurate
  - At 0 every reply would be the same, so there would be nothing to vote on
  - It makes the replies shorter
answer: At 0 every reply would be the same, so there would be nothing to vote on
explanation: >-
  The method needs different routes to the answer. One reply can be slightly worse at 0.7, and the vote makes up for it.
```

```question
id: usually-wrong
prompt: A model answers a kind of question correctly 40% of the time. In the simple model above, what does a vote of 15 do?
options:
  - It raises the chance of a right result
  - It lowers the chance of a right result
  - It makes no difference
answer: It lowers the chance of a right result
explanation: >-
  A vote strengthens the model's usual behaviour. Fix the prompt, or use a better model, before you add votes.
```

```question
id: count-unreadable
prompt: Three of five replies have no answer line, and the other two say 15. What is the agreement?
options:
  - 100%, because every readable reply agrees
  - 40%, because two of the five replies gave that answer
  - 60%, because three replies failed
answer: 40%, because two of the five replies gave that answer
explanation: >-
  Three failures are a warning. Dropping them from the total would hide it behind a perfect score.
```

```question
id: five-out-of-five
prompt: All five replies give the same answer. Is it certainly right?
answer: No. The replies come from the same model and prompt, so they can all share the same misunderstanding.
explanation: >-
  Agreement shows that the model is consistent. To know whether it is correct, compare it with answers you already know,
  as lesson 9 does.
```

## Hands-on

The prompt and the reader from lesson 4 are written for you. Write three functions:

- `sample_answers(model, question, count)` asks `count` times and returns the numbers, with `None` for an unreadable reply.
- `majority_vote(answers)` returns a `Vote`. `collections.Counter` does the counting; the ties are up to you.
- `chance_of_majority(p, count)` works out the table above.

Then run `python main.py`. Five replies from `llama3.2` can take a minute or more. The right answer is **15**. **Experiment:** set the temperature to 0 in `make_model` and run it again. What happens to the agreement, and does it mean anything?

## Recap and next

You sampled several routes, voted on the answers and worked out when voting helps and when it harms. **Next:** lesson 6 covers prompt templates and chains, so you can reuse all of this.
