# Awesome Recursive Self-Improvement (RSI) [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

[![RSI reading list](https://img.shields.io/badge/RSI%20focus-8-087869.svg)](https://hukcc.github.io/Awesome-Self-Improving-Agents/?rsi=1) [![Papers](https://img.shields.io/badge/Papers-24-blue.svg)](#find-your-papers) [![Code](https://img.shields.io/badge/With%20code-18-2ea44f.svg)](https://hukcc.github.io/Awesome-Self-Improving-Agents/?code=1) [![Browser](https://img.shields.io/badge/Interactive-Browser-blueviolet.svg)](https://hukcc.github.io/Awesome-Self-Improving-Agents/) [![Last commit](https://img.shields.io/github/last-commit/hukcc/Awesome-Self-Improving-Agents)](https://github.com/hukcc/Awesome-Self-Improving-Agents/commits/main)

**Can an AI agent get better at improving itself?**

In **recursive self-improvement (RSI)**, a change made in one round helps shape how the system proposes, evaluates or applies changes in the next. A useful test is to hold the original improver fixed and give it the same tasks and budget as the evolving one.

> **[Start with 8 RSI papers](https://hukcc.github.io/Awesome-Self-Improving-Agents/?rsi=1)** · [Explore all 24 papers](https://hukcc.github.io/Awesome-Self-Improving-Agents/) · [RSI reading guide](https://hukcc.github.io/Awesome-Self-Improving-Agents/?tab=guide) · [With code](https://hukcc.github.io/Awesome-Self-Improving-Agents/?code=1)

## RSI reading list

Start with the experiments that isolate the role of the improver. Then follow feedback through model updates and read the evidence on diminishing returns.

| Paper | Question to ask |
| --- | --- |
| [**Hyperagents**](https://arxiv.org/abs/2603.19461) | Does changing the meta agent help when the task agent can already change? |
| [**Darwin Godel Machine**](https://arxiv.org/abs/2505.22954) | What happens if the original coding agent writes every generation of edits? |
| [**STOP**](https://arxiv.org/abs/2310.02304) | Can a rewritten optimizer improve programs on tasks it never saw? |
| [**SICA**](https://arxiv.org/abs/2504.15228) | How does the system choose the agent that will make the next edit? |
| [**Self-Rewarding LMs**](https://arxiv.org/abs/2401.10020) | As the model learns from its own ratings, does it become a better judge? |
| [**CoEvo-RSI**](https://arxiv.org/abs/2612.06756) | Do later models and harnesses still work when paired with earlier versions? |
| [**BaseRSI**](https://arxiv.org/abs/2611.24578) | Can the next round start from a model that has absorbed what its harness taught it? |
| [**RSI Meta-Analysis**](https://arxiv.org/abs/2612.14864) | How much of the gain survives comparisons with the same compute budget? |

The other 16 papers cover supporting methods, benchmarks and baselines. A better second attempt alone does not establish RSI.

📖 [Worked example](docs/reading-guide.md#a-control-worth-remembering) · Why the same harness change helped one model checkpoint and hurt another.

## Table of Contents

- [RSI reading list](#rsi-reading-list)
- [Latest Updates](#latest-updates)
- [Find Your Papers](#find-your-papers)
- [Taxonomy](#taxonomy)
  - [Memory and reusable skills](#memory) · 5 papers
  - [Harness and code evolution](#harness) · 6 papers
  - [Model updates](#weights) · 7 papers
  - [Evaluation and limits](#evaluation) · 6 papers
- [Contributing](#contributing)

---

## Latest Updates

- **[2026/12]** Added an RSI reading list, a dedicated filter and two studies of how the improver itself changes, STOP and Hyperagents.
- **[2026/12]** Released the first 21 annotated papers, the interactive browser and a guide to evaluating transfer.

## Find Your Papers

[Memory and reusable skills](https://hukcc.github.io/Awesome-Self-Improving-Agents/?category=memory) · [Harness and code evolution](https://hukcc.github.io/Awesome-Self-Improving-Agents/?category=harness) · [Model updates](https://hukcc.github.io/Awesome-Self-Improving-Agents/?category=weights) · [Evaluation and limits](https://hukcc.github.io/Awesome-Self-Improving-Agents/?category=evaluation)

<details>
<summary><b>Browse by topic</b> · 4 topics · 24 papers</summary>

- **Memory and reusable skills** — [MixUA](#paper-2611-10439) · [Agent Workflow Memory](#paper-2409-07429) · [ExpeL](#paper-2308-10144) · [Voyager](#paper-2305-16291) · [Reflexion](#paper-2303-11366)
- **Harness and code evolution** — [CoEvo-RSI](#paper-2612-06756) · [Hyperagents](#paper-2603-19461) · [Darwin Godel Machine](#paper-2505-22954) · [SICA](#paper-2504-15228) · [ADAS](#paper-2408-08435) · [STOP](#paper-2310-02304)
- **Model updates** — [BaseRSI](#paper-2611-24578) · [SEAL](#paper-2506-10943) · [Absolute Zero](#paper-2505-03335) · [Self-Rewarding LMs](#paper-2401-10020) · [SPIN](#paper-2401-01335) · [ReST](#paper-2308-08998) · [STaR](#paper-2203-14465)
- **Evaluation and limits** — [RSI Meta-Analysis](#paper-2612-14864) · [SelfImprove-Bench](#paper-2611-02797) · [PAST-Bench](#paper-2608-04003) · [SkillsBench](#paper-2602-12670) · [Intrinsic Self-Correction](#paper-2310-01798) · [Self-Refine](#paper-2303-17651)

</details>

## Taxonomy

The RSI reading list cuts across these topics. Each paper below has one primary category. Some experiments isolate a recursive mechanism, while others measure what an agent can accomplish with fixed tools, memory or extra attempts.

| Topic | Question | Useful control |
| --- | --- | --- |
| 🔵 [Memory and reusable skills](#memory) | What does the agent carry into its next episode? | Reset the conversation and vary which memories or skill files remain accessible. |
| 🟢 [Harness and code evolution](#harness) | Which part of the agent code has changed? | Run old and new models with both versions of the harness. |
| 🟠 [Model updates](#weights) | What is retained in the weights? | Remove the extra instructions and check earlier tasks as well as new ones. |
| 🟣 [Evaluation and limits](#evaluation) | What counts as evidence of improvement? | Match inference budgets and separate retries, generalization and transfer. |

Dates refer to the first arXiv submission. Code badges link to verified project repositories. A dash means a code link has yet to be verified.

<a id="memory"></a>

## 🔵 Memory and reusable skills

<details open>
<summary><b>5 papers</b> · 4 with code</summary>

<table width="100%">
<thead><tr><th align="left" width="63%">Paper and experimental finding</th><th>Method / study</th><th>arXiv</th><th>Resources</th></tr></thead>
<tbody>
<tr>
  <td><a id="paper-2611-10439"></a><b><a href="https://arxiv.org/abs/2611.10439">Who Remembers What? Multi-Granularity Memory Extraction for Multi-User, Multi-Agent Interaction</a></b><br><sub>MixUA turns separate user-agent trajectories into lessons and files each one under a user-agent pair, a user, an agent, or everyone, depending on who benefits and what it may disclose. With five users and seven agents, pass rates rose by up to 16 points over no memory and up to 5 over a single global memory, and at most 0.02% of privacy probes found a planted private fact in a forbidden scope.</sub></td>
  <td align="center"><a href="https://hukcc.github.io/Awesome-Self-Improving-Agents/?paper=2611.10439">MixUA</a></td>
  <td align="center">2026/11</td>
  <td align="center">—</td>
</tr>
<tr>
  <td><a id="paper-2409-07429"></a><b><a href="https://arxiv.org/abs/2409.07429">Agent Workflow Memory</a></b><br><sub>The agent turns web navigation histories into reusable workflows, either from offline examples or from tasks it encounters online. On Mind2Web’s cross-domain split, the online version completed 35.5% of individual steps correctly but only 1.7% of entire tasks, a gap worth tracking in long workflows.</sub></td>
  <td align="center"><a href="https://hukcc.github.io/Awesome-Self-Improving-Agents/?paper=2409.07429">Agent Workflow Memory</a></td>
  <td align="center">2024/09</td>
  <td align="center"><a href="https://github.com/zorazrw/agent-workflow-memory"><img src="https://img.shields.io/badge/Code-Link-blue?logo=github" alt="Code" /></a></td>
</tr>
<tr>
  <td><a id="paper-2308-10144"></a><b><a href="https://arxiv.org/abs/2308.10144">ExpeL: LLM Agents Are Experiential Learners</a></b><br><sub>ExpeL compares successful and failed attempts to extract advice for future tasks. When adapting lessons from HotpotQA to FEVER, using target examples to revise the advice raised success from 65% to 70%, with both agents seeing the same examples at inference.</sub></td>
  <td align="center"><a href="https://hukcc.github.io/Awesome-Self-Improving-Agents/?paper=2308.10144">ExpeL</a></td>
  <td align="center">2023/08</td>
  <td align="center"><a href="https://github.com/LeapLabTHU/ExpeL"><img src="https://img.shields.io/badge/Code-Link-blue?logo=github" alt="Code" /></a></td>
</tr>
<tr>
  <td><a id="paper-2305-16291"></a><b><a href="https://arxiv.org/abs/2305.16291">Voyager: An Open-Ended Embodied Agent with Large Language Models</a></b><br><sub>Voyager saves successful Minecraft programs as skills and retrieves them to build more complex behaviors. The authors emptied its inventory and moved it to a fresh world, where it reused the library to solve unseen tasks that the baselines failed within 50 prompting iterations.</sub></td>
  <td align="center"><a href="https://hukcc.github.io/Awesome-Self-Improving-Agents/?paper=2305.16291">Voyager</a></td>
  <td align="center">2023/05</td>
  <td align="center"><a href="https://github.com/MineDojo/Voyager"><img src="https://img.shields.io/badge/Code-Link-blue?logo=github" alt="Code" /></a></td>
</tr>
<tr>
  <td><a id="paper-2303-11366"></a><b><a href="https://arxiv.org/abs/2303.11366">Reflexion: Language Agents with Verbal Reinforcement Learning</a></b><br><sub>After a failed attempt, the agent writes a short reflection and reads it before trying the same task again. In the HotPotQA ablation with gold context, adding reflection improved accuracy by eight percentage points over replaying the most recent attempt alone.</sub></td>
  <td align="center"><a href="https://hukcc.github.io/Awesome-Self-Improving-Agents/?paper=2303.11366">Reflexion</a></td>
  <td align="center">2023/03</td>
  <td align="center"><a href="https://github.com/noahshinn/reflexion"><img src="https://img.shields.io/badge/Code-Link-blue?logo=github" alt="Code" /></a></td>
</tr>
</tbody>
</table>

</details>

<a id="harness"></a>

## 🟢 Harness and code evolution

<details open>
<summary><b>6 papers</b> · 5 with code</summary>

<table width="100%">
<thead><tr><th align="left" width="63%">Paper and experimental finding</th><th>Method / study</th><th>arXiv</th><th>Resources</th></tr></thead>
<tbody>
<tr>
  <td><a id="paper-2612-06756"></a><b><a href="https://arxiv.org/abs/2612.06756">CoEvo-RSI: A Recursive Self-Improvement Framework for Long-Horizon Model--Harness Co-Evolution</a></b><br><sub>CoEvo-RSI updates both model weights and the code that mediates the agent’s actions. On Terminal-Bench 2, swapping the round-13 harness for the round-40 harness hurt the round-13 model by 2.4 percentage points and helped the round-40 model by 6.3 points.</sub></td>
  <td align="center"><a href="https://hukcc.github.io/Awesome-Self-Improving-Agents/?paper=2612.06756">CoEvo-RSI</a></td>
  <td align="center">2026/12</td>
  <td align="center">—</td>
</tr>
<tr>
  <td><a id="paper-2603-19461"></a><b><a href="https://arxiv.org/abs/2603.19461">Hyperagents</a></b><br><sub>A hyperagent can edit both the agent solving a task and the meta agent that proposes changes. In Figure 2, allowing the meta agent to evolve improved test performance on paper review and robotics reward design compared with keeping the initial meta agent fixed.</sub></td>
  <td align="center"><a href="https://hukcc.github.io/Awesome-Self-Improving-Agents/?paper=2603.19461">Hyperagents</a></td>
  <td align="center">2026/03</td>
  <td align="center"><a href="https://github.com/facebookresearch/Hyperagents"><img src="https://img.shields.io/badge/Code-Link-blue?logo=github" alt="Code" /></a></td>
</tr>
<tr>
  <td><a id="paper-2505-22954"></a><b><a href="https://arxiv.org/abs/2505.22954">Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents</a></b><br><sub>Coding agents modify themselves and enter an archive that future generations can branch from. On SWE-bench, the full system outperformed two controls that separately kept the original agent in charge of making edits or restricted edits to the latest working version.</sub></td>
  <td align="center"><a href="https://hukcc.github.io/Awesome-Self-Improving-Agents/?paper=2505.22954">Darwin Godel Machine</a></td>
  <td align="center">2025/05</td>
  <td align="center"><a href="https://github.com/jennyzzt/dgm"><img src="https://img.shields.io/badge/Code-Link-blue?logo=github" alt="Code" /></a></td>
</tr>
<tr>
  <td><a id="paper-2504-15228"></a><b><a href="https://arxiv.org/abs/2504.15228">A Self-Improving Coding Agent</a></b><br><sub>SICA edits its own code, including the tools it uses to locate symbols and change files. Its score rose from 17% to 53% on a fixed random sample of 50 SWE-bench Verified problems that the authors evaluated repeatedly during development.</sub></td>
  <td align="center"><a href="https://hukcc.github.io/Awesome-Self-Improving-Agents/?paper=2504.15228">SICA</a></td>
  <td align="center">2025/04</td>
  <td align="center"><a href="https://github.com/MaximeRobeyns/self_improving_coding_agent"><img src="https://img.shields.io/badge/Code-Link-blue?logo=github" alt="Code" /></a></td>
</tr>
<tr>
  <td><a id="paper-2408-08435"></a><b><a href="https://arxiv.org/abs/2408.08435">Automated Design of Agentic Systems</a></b><br><sub>A separate design agent writes code for new agents after reviewing earlier designs and their scores. The authors transferred three designs discovered on multilingual math problems to DROP, where all three beat the hand-designed baselines on reading comprehension.</sub></td>
  <td align="center"><a href="https://hukcc.github.io/Awesome-Self-Improving-Agents/?paper=2408.08435">ADAS</a></td>
  <td align="center">2024/08</td>
  <td align="center"><a href="https://github.com/ShengranHu/ADAS"><img src="https://img.shields.io/badge/Code-Link-blue?logo=github" alt="Code" /></a></td>
</tr>
<tr>
  <td><a id="paper-2310-02304"></a><b><a href="https://arxiv.org/abs/2310.02304">Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation</a></b><br><sub>STOP uses a code optimizer to rewrite its own search procedure while keeping the language model fixed. In Table 1, an optimizer selected after four rounds beat the starting optimizer on all five new tasks, though individual runs did not improve monotonically.</sub></td>
  <td align="center"><a href="https://hukcc.github.io/Awesome-Self-Improving-Agents/?paper=2310.02304">STOP</a></td>
  <td align="center">2023/10</td>
  <td align="center"><a href="https://github.com/microsoft/stop"><img src="https://img.shields.io/badge/Code-Link-blue?logo=github" alt="Code" /></a></td>
</tr>
</tbody>
</table>

</details>

<a id="weights"></a>

## 🟠 Model updates

<details open>
<summary><b>7 papers</b> · 5 with code</summary>

<table width="100%">
<thead><tr><th align="left" width="63%">Paper and experimental finding</th><th>Method / study</th><th>arXiv</th><th>Resources</th></tr></thead>
<tbody>
<tr>
  <td><a id="paper-2611-24578"></a><b><a href="https://arxiv.org/abs/2611.24578">BaseRSI: Recursive Self-Improvement of a Base Vision-Language Model via Training-Free Harness Internalization</a></b><br><sub>BaseRSI measures how a harness changes activations inside a vision-language model and uses those differences to edit its weights. Across five held-out benchmarks, repeated edits fitted on the student’s own responses achieved 70.7% mean accuracy, versus 68.3% for the same number of fits on teacher responses.</sub></td>
  <td align="center"><a href="https://hukcc.github.io/Awesome-Self-Improving-Agents/?paper=2611.24578">BaseRSI</a></td>
  <td align="center">2026/11</td>
  <td align="center"><a href="https://github.com/beita6969/BaseRSI"><img src="https://img.shields.io/badge/Code-Link-blue?logo=github" alt="Code" /></a></td>
</tr>
<tr>
  <td><a id="paper-2506-10943"></a><b><a href="https://arxiv.org/abs/2506.10943">Self-Adapting Language Models</a></b><br><sub>SEAL generates its own fine-tuning examples and update instructions, then uses downstream performance after the update to reward successful edits. In the sequential editing experiment (Figure 6), accuracy on earlier passages gradually declined as the model incorporated new ones.</sub></td>
  <td align="center"><a href="https://hukcc.github.io/Awesome-Self-Improving-Agents/?paper=2506.10943">SEAL</a></td>
  <td align="center">2025/06</td>
  <td align="center"><a href="https://github.com/Continual-Intelligence/SEAL"><img src="https://img.shields.io/badge/Code-Link-blue?logo=github" alt="Code" /></a></td>
</tr>
<tr>
  <td><a id="paper-2505-03335"></a><b><a href="https://arxiv.org/abs/2505.03335">Absolute Zero: Reinforced Self-play Reasoning with Zero Data</a></b><br><sub>A single model proposes and solves programming tasks, using code execution to check its work. In the 7B ablation (Table 2), training both roles produced an average score of 46.8 across coding and math, compared with 45.4 when training only the solver.</sub></td>
  <td align="center"><a href="https://hukcc.github.io/Awesome-Self-Improving-Agents/?paper=2505.03335">Absolute Zero</a></td>
  <td align="center">2025/05</td>
  <td align="center"><a href="https://github.com/LeapLabTHU/Absolute-Zero-Reasoner"><img src="https://img.shields.io/badge/Code-Link-blue?logo=github" alt="Code" /></a></td>
</tr>
<tr>
  <td><a id="paper-2401-10020"></a><b><a href="https://arxiv.org/abs/2401.10020">Self-Rewarding Language Models</a></b><br><sub>The model scores its own candidate answers and uses the resulting preferences for iterative direct preference optimization. Its AlpacaEval 2.0 win rate rose from 9.94% to 20.44% between iterations one and three, though average response length more than doubled over the same period.</sub></td>
  <td align="center"><a href="https://hukcc.github.io/Awesome-Self-Improving-Agents/?paper=2401.10020">Self-Rewarding LMs</a></td>
  <td align="center">2024/01</td>
  <td align="center">—</td>
</tr>
<tr>
  <td><a id="paper-2401-01335"></a><b><a href="https://arxiv.org/abs/2401.01335">Self-Play Fine-Tuning Converts Weak Language Models to Strong Language Models</a></b><br><sub>SPIN trains a model to favor existing reference answers over responses sampled from its previous checkpoint. On MT-Bench, Zephyr-7B’s score rose from 5.94 to 6.78 by iteration two (Table 6), with the original demonstrations still supplying the positive examples.</sub></td>
  <td align="center"><a href="https://hukcc.github.io/Awesome-Self-Improving-Agents/?paper=2401.01335">SPIN</a></td>
  <td align="center">2024/01</td>
  <td align="center"><a href="https://github.com/uclaml/SPIN"><img src="https://img.shields.io/badge/Code-Link-blue?logo=github" alt="Code" /></a></td>
</tr>
<tr>
  <td><a id="paper-2308-08998"></a><b><a href="https://arxiv.org/abs/2308.08998">Reinforced Self-Training (ReST) for Language Modeling</a></b><br><sub>ReST samples translations, filters them with a learned reward model, and reuses the selected examples for offline updates. Human raters preferred every tested variant to the behavior cloning baseline, yet their ranking of the variants differed from the reward model’s ranking (Figure 7).</sub></td>
  <td align="center"><a href="https://hukcc.github.io/Awesome-Self-Improving-Agents/?paper=2308.08998">ReST</a></td>
  <td align="center">2023/08</td>
  <td align="center">—</td>
</tr>
<tr>
  <td><a id="paper-2203-14465"></a><b><a href="https://arxiv.org/abs/2203.14465">STaR: Bootstrapping Reasoning With Reasoning</a></b><br><sub>STaR fine-tunes a model on its own explanations for correct answers and retries failed questions with the answer supplied as a hint. On CommonsenseQA, adding this second chance during training raised GPT-J’s accuracy from 68.8% to 72.5% (Table 1).</sub></td>
  <td align="center"><a href="https://hukcc.github.io/Awesome-Self-Improving-Agents/?paper=2203.14465">STaR</a></td>
  <td align="center">2022/03</td>
  <td align="center"><a href="https://github.com/ezelikman/STaR"><img src="https://img.shields.io/badge/Code-Link-blue?logo=github" alt="Code" /></a></td>
</tr>
</tbody>
</table>

</details>

<a id="evaluation"></a>

## 🟣 Evaluation and limits

<details open>
<summary><b>6 papers</b> · 4 with code</summary>

<table width="100%">
<thead><tr><th align="left" width="63%">Paper and experimental finding</th><th>Method / study</th><th>arXiv</th><th>Resources</th></tr></thead>
<tbody>
<tr>
  <td><a id="paper-2612-14864"></a><b><a href="https://arxiv.org/abs/2612.14864">Recursive Self-Improvement of Large Language Models: A Meta-Analysis</a></b><br><sub>This review covers 55 studies of weight updates on math and programming tasks. Among results that tracked three rounds, each successive round added less on average, and the scarcity of compute-matched controls leaves the contribution of recursion itself uncertain.</sub></td>
  <td align="center"><a href="https://hukcc.github.io/Awesome-Self-Improving-Agents/?paper=2612.14864">RSI Meta-Analysis</a></td>
  <td align="center">2026/12</td>
  <td align="center">—</td>
</tr>
<tr>
  <td><a id="paper-2611-02797"></a><b><a href="https://arxiv.org/abs/2611.02797">SelfImprove-Bench: Evaluating Generalization in Self-Improving Agents</a></b><br><sub>Five tests range from replaying familiar game instances to transferring across games that require different capabilities. Even within the reasoning category, all three methods improved when transferring from Hero to Sweepmine and lost ground when the direction was reversed.</sub></td>
  <td align="center"><a href="https://hukcc.github.io/Awesome-Self-Improving-Agents/?paper=2611.02797">SelfImprove-Bench</a></td>
  <td align="center">2026/11</td>
  <td align="center"><a href="https://github.com/theseus-labs-rsi/SelfImprove-Bench"><img src="https://img.shields.io/badge/Code-Link-blue?logo=github" alt="Code" /></a></td>
</tr>
<tr>
  <td><a id="paper-2608-04003"></a><b><a href="https://arxiv.org/abs/2608.04003">PAST-Bench: Benchmarking the Foundations of Recursive Self-Improvement in Personal Agents</a></b><br><sub>Agents start each task in a fresh session, with retained experience enabled or disabled across matched task sequences. Similar gains on later tasks can hide different behavior, so the benchmark checks whether agents actually saved, retrieved, and updated the relevant information.</sub></td>
  <td align="center"><a href="https://hukcc.github.io/Awesome-Self-Improving-Agents/?paper=2608.04003">PAST-Bench</a></td>
  <td align="center">2026/08</td>
  <td align="center"><a href="https://github.com/Gen-Verse/PAST-Bench"><img src="https://img.shields.io/badge/Code-Link-blue?logo=github" alt="Code" /></a></td>
</tr>
<tr>
  <td><a id="paper-2602-12670"></a><b><a href="https://arxiv.org/abs/2602.12670">SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks</a></b><br><sub>Version 4 tests 18 model and harness combinations on the same 87 tasks with and without curated skills. Mean pass rates rose from 33.9% to 50.5%, leaving open whether agents could reproduce those gains after losing access to the skill files.</sub></td>
  <td align="center"><a href="https://hukcc.github.io/Awesome-Self-Improving-Agents/?paper=2602.12670">SkillsBench</a></td>
  <td align="center">2026/02</td>
  <td align="center"><a href="https://github.com/benchflow-ai/skillsbench"><img src="https://img.shields.io/badge/Code-Link-blue?logo=github" alt="Code" /></a></td>
</tr>
<tr>
  <td><a id="paper-2310-01798"></a><b><a href="https://arxiv.org/abs/2310.01798">Large Language Models Cannot Self-Correct Reasoning Yet</a></b><br><sub>On GSM8K, GPT-3.5 scored 75.9% initially and 84.3% when an oracle identified answers to revise. Without that signal, accuracy fell to 75.1% after one round, illustrating how much the decision to retry can influence measured self-correction.</sub></td>
  <td align="center"><a href="https://hukcc.github.io/Awesome-Self-Improving-Agents/?paper=2310.01798">Intrinsic Self-Correction</a></td>
  <td align="center">2023/10</td>
  <td align="center">—</td>
</tr>
<tr>
  <td><a id="paper-2303-17651"></a><b><a href="https://arxiv.org/abs/2303.17651">Self-Refine: Iterative Refinement with Self-Feedback</a></b><br><sub>A single model drafts, critiques, and revises an answer without updating its weights. Specific feedback outperforms generic advice and feedback-free revision on all three tasks in Table 2, an ablation that measures improvements to the current output.</sub></td>
  <td align="center"><a href="https://hukcc.github.io/Awesome-Self-Improving-Agents/?paper=2303.17651">Self-Refine</a></td>
  <td align="center">2023/03</td>
  <td align="center"><a href="https://github.com/madaan/self-refine"><img src="https://img.shields.io/badge/Code-Link-blue?logo=github" alt="Code" /></a></td>
</tr>
</tbody>
</table>

</details>

---

## Contributing

For an RSI paper, tell us what changes, how the next round uses it and which experiment tests its contribution. We also welcome baselines and evaluations that clarify the limits of RSI.

To add a paper, edit [data/papers.json](data/papers.json). Include the first arXiv year, a short name, the full title and a two-sentence experimental note. Use an empty string for unverified code links. To include a paper in the RSI reading list, add an `rsi` object with a consecutive integer `order` and a short `question`. Run `python3 scripts/generate_readme.py`, then `python3 scripts/generate_readme.py --check`. The website reads the same records directly.

To preview locally, run `python3 -m http.server 8000` from the repository root and open [localhost](http://localhost:8000/).

Curated by [Yiyang Huang](https://hukcc.github.io/).
