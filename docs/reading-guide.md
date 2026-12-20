# Reading recursive self-improvement (RSI) papers

[Back to the list](../README.md)

## Can an agent get better at improving itself?

[Browse the RSI reading list](https://hukcc.github.io/Awesome-Self-Improving-Agents/?rsi=1)

A coding agent can get better at solving tasks while the program that proposes edits stays unchanged. To look for recursion, trace which version writes or evaluates the next edit. To measure its contribution, give the original and updated improvers the same starting point, task distribution and budget.

1. **Identify the improver.** [SICA](https://arxiv.org/abs/2504.15228) selects a version to make the next edit. [STOP, Table 1](https://arxiv.org/pdf/2310.02304#page=6) tests whether a revised optimizer transfers to five new tasks.
2. **Keep the first improver fixed.** Compare the ablations in [Darwin Gödel Machine, §4.3](https://arxiv.org/pdf/2505.22954#page=6) and [Hyperagents, Figure 2](https://arxiv.org/pdf/2603.19461#page=9). Can the task solver still change in the control condition?
3. **Follow the feedback.** In [Self-Rewarding LMs](https://arxiv.org/abs/2401.10020), the updated model evaluates candidate answers for further training. Read the judgment results separately from answer quality.
4. **Track the model and its tools.** [BaseRSI](https://arxiv.org/abs/2611.24578) writes information from a harness into model weights. [CoEvo-RSI](https://arxiv.org/abs/2612.06756) evolves both components. The example below checks how well they work together.
5. **Check the budget.** The [RSI meta-analysis](https://arxiv.org/abs/2612.14864) focuses on repeated weight updates. Which studies compare an equal amount of training or sampling with and without recursion?

## Supporting methods and controls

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

The matched system gained 9.2 points between rounds 13 and 40. The same harness change had opposite effects on the two models. This makes compatibility a separate question to test. These four cells alone cannot tell us whether the later harness will help another model family. To isolate the value of recursion, also compare against a run in which the same fixed agent proposes every harness update.

## Reading checklist

- **State.** After resetting the conversation, what persists in memory, skill files, code or model weights?
- **Feedback.** Does a human, a verifier, another model or the same agent decide what to keep?
- **Budget.** What would an unchanged agent achieve with the same number of calls, tokens and tool executions?
- **Transfer.** Are the test cases new instances, new tasks or new environments? What happens on earlier tasks?
- **Recursion.** Does the new agent become better at producing the next improvement? Look for a comparison with a fixed improver.
