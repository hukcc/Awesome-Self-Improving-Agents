# Reading self-improvement papers

[Back to the list](../README.md)

## Start with a question

| Question | Read together | What to compare |
| --- | --- | --- |
| Can feedback help beyond a single answer? | [Self-Refine](https://arxiv.org/abs/2303.17651) and [ExpeL](https://arxiv.org/abs/2308.10144) | Revising a draft versus transferring advice to a different task |
| Do reusable skills survive a reset? | [Voyager](https://arxiv.org/abs/2305.16291) and [SkillsBench](https://arxiv.org/abs/2602.12670) | What the agent learned or was given, and which files it can read at test time |
| Did a better model need a different harness? | [CoEvo-RSI](https://arxiv.org/abs/2612.06756) and [BaseRSI](https://arxiv.org/abs/2611.24578) | Swapping the code around the model versus writing its effect into weights |
| What happens after repeated updates? | [SEAL](https://arxiv.org/abs/2506.10943) and [SelfImprove-Bench](https://arxiv.org/abs/2611.02797) | Retention of old knowledge, performance on new examples and transfer to different tasks |

## A control worth remembering

In [CoEvo-RSI, Figure 2a](https://arxiv.org/pdf/2612.06756#page=6), the authors crossed model checkpoints with versions of the *harness*, the code that controls how an agent acts. These four cells show held-out success rates on Terminal-Bench 2.

| Model | Round 13 harness | Round 40 harness | Effect of switching harnesses |
| --- | ---: | ---: | ---: |
| Round 13 | 35.4% | 33.0% | −2.4 percentage points |
| Round 40 | 38.3% | 44.6% | +6.3 percentage points |

The matched system gained 9.2 points between rounds 13 and 40. The same harness change had opposite effects on the two models. This makes compatibility a separate question to test. These four cells alone cannot tell us whether the later harness will help another model family.

## Reading checklist

- **State.** After resetting the conversation, what persists in memory, skill files, code or model weights?
- **Feedback.** Does a human, a verifier, another model or the same agent decide what to keep?
- **Budget.** What would an unchanged agent achieve with the same number of calls, tokens and tool executions?
- **Transfer.** Are the test cases new instances, new tasks or new environments? What happens on earlier tasks?
- **Recursion.** Does the new agent become better at producing the next improvement? Look for a comparison with a fixed improver.
