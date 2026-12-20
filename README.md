# Awesome Self-Improving Agents

**What does an agent keep after a successful attempt, and does it help on the next task?**

A reading guide to **21 papers** on agent memory, reusable skills, executable harnesses, model updates and evaluation. Each entry pairs a mechanism with an experiment that helps interpret the result. The numbers below come from the papers and are meaningful within their own experimental settings.

[Memory and skills](#memory-and-reusable-skills) · [Harnesses](#harness-and-code-evolution) · [Model updates](#model-updates) · [Evaluation](#evaluation-and-limits) · [Contributing](#contributing)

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

## Memory and reusable skills

*What does the agent write down, and can a future episode use it?*

- **[Agent Workflow Memory](https://arxiv.org/abs/2409.07429)** (2024)  
  The agent turns web navigation histories into reusable workflows, either from offline examples or from tasks it encounters online. On Mind2Web’s cross-domain split, the online version completed 35.5% of individual steps correctly but only 1.7% of entire tasks, a gap worth tracking in long workflows.

- **[ExpeL: LLM Agents Are Experiential Learners](https://arxiv.org/abs/2308.10144)** (2023)  
  ExpeL compares successful and failed attempts to extract advice for future tasks. When adapting lessons from HotpotQA to FEVER, using target examples to revise the advice raised success from 65% to 70%, with both agents seeing the same examples at inference.

- **[Voyager: An Open-Ended Embodied Agent with Large Language Models](https://arxiv.org/abs/2305.16291)** (2023)  
  Voyager saves successful Minecraft programs as skills and retrieves them to build more complex behaviors. The authors emptied its inventory and moved it to a fresh world, where it reused the library to solve unseen tasks that the baselines failed within 50 prompting iterations.

- **[Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366)** (2023)  
  After a failed attempt, the agent writes a short reflection and reads it before trying the same task again. In the HotPotQA ablation with gold context, adding reflection improved accuracy by eight percentage points over replaying the most recent attempt alone.

## Harness and code evolution

*Who proposes an edit, which tests select it, and what happens if we swap out the model?*

- **[CoEvo-RSI: A Recursive Self-Improvement Framework for Long-Horizon Model--Harness Co-Evolution](https://arxiv.org/abs/2612.06756)** (2026)  
  CoEvo-RSI updates both model weights and the code that mediates the agent’s actions. On Terminal-Bench 2, swapping the round-13 harness for the round-40 harness hurt the round-13 model by 2.4 percentage points and helped the round-40 model by 6.3 points.

- **[Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954)** (2025)  
  Coding agents modify themselves and enter an archive that future generations can branch from. On SWE-bench, the full system outperformed two controls that separately kept the original agent in charge of making edits or restricted edits to the latest working version.

- **[A Self-Improving Coding Agent](https://arxiv.org/abs/2504.15228)** (2025)  
  SICA edits its own code, including the tools it uses to locate symbols and change files. Its score rose from 17% to 53% on a fixed random sample of 50 SWE-bench Verified problems that the authors evaluated repeatedly during development.

- **[Automated Design of Agentic Systems](https://arxiv.org/abs/2408.08435)** (2024)  
  A separate design agent writes code for new agents after reviewing earlier designs and their scores. The authors transferred three designs discovered on multilingual math problems to DROP, where all three beat the hand-designed baselines on reading comprehension.

## Model updates

*Which signals change the weights? Track who supplies the examples, the rewards and the checks on the updated model.*

- **[BaseRSI: Recursive Self-Improvement of a Base Vision-Language Model via Training-Free Harness Internalization](https://arxiv.org/abs/2611.24578)** (2026)  
  BaseRSI measures how a harness changes activations inside a vision-language model and uses those differences to edit its weights. Across five held-out benchmarks, repeated edits fitted on the student’s own responses achieved 70.7% mean accuracy, versus 68.3% for the same number of fits on teacher responses.

- **[Self-Adapting Language Models](https://arxiv.org/abs/2506.10943)** (2025)  
  SEAL generates its own fine-tuning examples and update instructions, then uses downstream performance after the update to reward successful edits. In the sequential editing experiment (Figure 6), accuracy on earlier passages gradually declined as the model incorporated new ones.

- **[Absolute Zero: Reinforced Self-play Reasoning with Zero Data](https://arxiv.org/abs/2505.03335)** (2025)  
  A single model proposes and solves programming tasks, using code execution to check its work. In the 7B ablation (Table 2), training both roles produced an average score of 46.8 across coding and math, compared with 45.4 when training only the solver.

- **[Self-Rewarding Language Models](https://arxiv.org/abs/2401.10020)** (2024)  
  The model scores its own candidate answers and uses the resulting preferences for iterative direct preference optimization. Its AlpacaEval 2.0 win rate rose from 9.94% to 20.44% between iterations one and three, though average response length more than doubled over the same period.

- **[Self-Play Fine-Tuning Converts Weak Language Models to Strong Language Models](https://arxiv.org/abs/2401.01335)** (2024)  
  SPIN trains a model to favor existing reference answers over responses sampled from its previous checkpoint. On MT-Bench, Zephyr-7B’s score rose from 5.94 to 6.78 by iteration two (Table 6), with the original demonstrations still supplying the positive examples.

- **[Reinforced Self-Training (ReST) for Language Modeling](https://arxiv.org/abs/2308.08998)** (2023)  
  ReST samples translations, filters them with a learned reward model, and reuses the selected examples for offline updates. Human raters preferred every tested variant to the behavior cloning baseline, yet their ranking of the variants differed from the reward model’s ranking (Figure 7).

- **[STaR: Bootstrapping Reasoning With Reasoning](https://arxiv.org/abs/2203.14465)** (2022)  
  STaR fine-tunes a model on its own explanations for correct answers and retries failed questions with the answer supplied as a hint. On CommonsenseQA, adding this second chance during training raised GPT-J’s accuracy from 68.8% to 72.5% (Table 1).

## Evaluation and limits

*These papers include benchmarks, controls and examples of within-task revision. A higher score on a second attempt leaves open whether the agent will improve on a fresh problem.*

- **[Recursive Self-Improvement of Large Language Models: A Meta-Analysis](https://arxiv.org/abs/2612.14864)** (2026)  
  This review covers 55 studies of weight updates on math and programming tasks. Among results that tracked three rounds, each successive round added less on average, and the scarcity of compute-matched controls leaves the contribution of recursion itself uncertain.

- **[SelfImprove-Bench: Evaluating Generalization in Self-Improving Agents](https://arxiv.org/abs/2611.02797)** (2026)  
  Five tests range from replaying familiar game instances to transferring across games that require different capabilities. Even within the reasoning category, all three methods improved when transferring from Hero to Sweepmine and lost ground when the direction was reversed.

- **[PAST-Bench: Benchmarking the Foundations of Recursive Self-Improvement in Personal Agents](https://arxiv.org/abs/2608.04003)** (2026)  
  Agents start each task in a fresh session, with retained experience enabled or disabled across matched task sequences. Similar gains on later tasks can hide different behavior, so the benchmark checks whether agents actually saved, retrieved, and updated the relevant information.

- **[SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks](https://arxiv.org/abs/2602.12670)** (2026)  
  Version 4 tests 18 model and harness combinations on the same 87 tasks with and without curated skills. Mean pass rates rose from 33.9% to 50.5%, leaving open whether agents could reproduce those gains after losing access to the skill files.

- **[Large Language Models Cannot Self-Correct Reasoning Yet](https://arxiv.org/abs/2310.01798)** (2023)  
  On GSM8K, GPT-3.5 scored 75.9% initially and 84.3% when an oracle identified answers to revise. Without that signal, accuracy fell to 75.1% after one round, illustrating how much the decision to retry can influence measured self-correction.

- **[Self-Refine: Iterative Refinement with Self-Feedback](https://arxiv.org/abs/2303.17651)** (2023)  
  A single model drafts, critiques, and revises an answer without updating its weights. Specific feedback outperforms generic advice and feedback-free revision on all three tasks in Table 2, an ablation that measures improvements to the current output.

## Reading checklist

- **State.** After resetting the conversation, what persists in memory, skill files, code or model weights?
- **Feedback.** Does a human, a verifier, another model or the same agent decide what to keep?
- **Budget.** What would an unchanged agent achieve with the same number of calls, tokens and tool executions?
- **Transfer.** Are the test cases new instances, new tasks or new environments? What happens on earlier tasks?
- **Recursion.** Does the new agent become better at producing the next improvement? Look for a comparison with a fixed improver.

## Contributing

Open an issue or pull request with a public paper link, the component that changes, and a specific table, figure or ablation. In two sentences, describe how the method works and the comparison that makes the result useful. Include the version if a revision changes the finding.

Curated by [Yiyang Huang](https://hukcc.github.io/).
