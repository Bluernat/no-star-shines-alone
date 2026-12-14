# A light project workflow with AI

The group leads the research. AI can question, explain, search, prove, code,
test, and edit when asked, but the group decides the question, plan, and final
claims. The files under `AI/` make that process easy to continue and audit.

Use one application for each job:

- **GitHub Desktop:** branches, changed-file review, commits, pulling, pushing,
  and starting pull requests;
- **VS Code:** writing LaTeX, Markdown, and Python;
- **Codex Desktop:** AI-assisted work in the local project folder; and
- **GitHub in the browser:** collaborator access and pull-request discussion,
  review, and merging.

Git is working underneath GitHub Desktop, but the normal workflow does not
require terminal commands.

## The basic cycle

For each coherent task:

1. In GitHub Desktop, switch to `main` and select **Fetch origin** followed by
   **Pull origin** if an update is available.
2. Agree on a small task and create a short-lived branch in GitHub Desktop.
3. State your understanding and proposed plan before asking AI for work.
4. Open the same folder in Codex Desktop using **Local** mode. Ask AI to review
   the plan or help at the level you want.
5. Check the result yourselves.
6. Update the relevant `AI/` records and prompt log.
7. Return to GitHub Desktop, review the changed files, commit, push, and start
   a pull request.
8. Let another group member review it on GitHub before merging into `main`.

## Which AI file should we update?

| File | Update it when... |
|---|---|
| `PROJECT.md` | a durable question, convention, scope choice, or repository path changes |
| `STATUS.md` | a substantial session ends, work changes hands, or the next actions change |
| `DECISIONS.md` | the group chooses between meaningful alternatives |
| `ATTEMPTS.md` | an important approach succeeds, partly works, fails, or stays inconclusive |
| `SOURCES.md` | a paper, theorem, dataset, or software source becomes relevant or is checked |
| `PROOF_STATUS.md` | the formulation, dependencies, status, or verification of a claim changes |
| `EXPERIMENTS.md` | a substantial simulation is planned, run, checked, or abandoned |
| `DATA.md` | data provenance, preprocessing, analysis rules, or limitations change |
| `PROMPTS/` | an AI session materially influences submitted research work |
| `AI_USE_SUMMARY.md` | near the end, when the group prepares the final audit summary |

`PROJECT.md` is long-term memory. `STATUS.md` is the current handoff. You do
not need a separate handoff file.

Keep the records short and link them with IDs such as `ATT-003`, `DEC-002`, and
`EXP-004`. Do not paste an entire chat into five different files.

## Keep branches shallow

Use this shape:

```text
main
├── theory/check-second-moment
├── simulation/finite-size-threshold
├── data/clean-edge-list
└── writing/introduction
```

Every task branch starts directly from an up-to-date `main`. Do not create a
new task branch from another unfinished task branch.

Good branch names describe one job:

- `theory/check-lemma-2`
- `simulation/degree-scaling`
- `data/document-preprocessing`
- `writing-methods-section`
- `fix-bibliography`

Keep a branch for hours or a few days, not for the entire project. If a branch
becomes too large to review, split the remaining work into a new task after the
reviewable part is merged.

### Group habits that prevent conflicts

- One person owns a branch while it is active.
- Do not edit the same report paragraph or source file on two branches if you
  can avoid it.
- In GitHub Desktop, fetch and pull `main` before creating a branch.
- Push from GitHub Desktop at the end of a work session so the group can see
  the work.
- Use a pull request even for internal group work; it records the discussion.
- Prefer a normal merge for substantial work so the individual commits remain
  visible. A tiny typo-only branch may be squashed.
- Delete a merged branch. `main` remains the only long-lived branch.
- Never force-push or rewrite shared history unless every affected group member
  understands and agrees.

## Use Codex Desktop without extra branch complexity

For the standard course workflow, first create or select the task branch in
GitHub Desktop. Then open the same repository folder in Codex Desktop and use
**Local** mode.

Do not use a Codex worktree at first. A worktree creates a separate checkout,
which is useful for advanced parallel work but makes it harder for a beginner
to see where the changes live.

Let GitHub Desktop control the repository history. Do not ask Codex to switch
branches, commit, push, merge, or open a pull request. This avoids two
applications trying to manage the same workflow. Codex can still read the
current branch, edit files, run checks, and show you the changes.

Add this sentence to a prompt when useful:

> Work only in the current local branch. Do not create or switch branches,
> create a worktree, commit, push, merge, or open a pull request. We manage
> those actions in GitHub Desktop.

Save files before moving between VS Code and Codex. Avoid manually editing the
same file while Codex is actively changing it.

## How to write a useful prompt

A good prompt does not need to sound clever. Make these six things clear:

1. **Goal:** the research question or problem you are working on.
2. **Context:** the relevant files, definitions, results, data, and earlier work.
3. **Your understanding and plan:** what you currently think and what you
   propose to try.
4. **Desired deliverable:** what you want back, such as criticism, a proof
   audit, a plot, code, a table, a source check, or an edited paragraph.
5. **Constraints:** what the AI may change, what it must preserve, and what is
   outside the task.
6. **Done when:** the checks or evidence that would make the task complete.

The **desired deliverable** and **done when** are different. The deliverable
says what should be produced. “Done when” says how you will know it is ready to
review. For example, the deliverable might be a simulation script and a plot;
the task is done when the script has a fixed seed, runs without errors, and has
been checked on a small case with a known answer.

In research, describe the form of the desired result without demanding a
particular scientific conclusion. The answer may be positive, negative, or
inconclusive. Asking AI to confirm the answer you hope for encourages it to
overlook contrary evidence.

You can use this pattern:

> **Goal:** We are investigating [question]. **Context:** The relevant
> definitions, work, and files are [...]. **Our understanding and plan:** We
> currently think [...] and propose [...]. First act as a critic and identify
> missing assumptions or risks. **Desired deliverable:** Produce [...].
> **Constraints:** Do not change [...] and do not assume the conclusion we hope
> to find. **Done when:** [...]. Mark any unverified claims and explain how we
> can check the result.

### A bad and a better research prompt

**Too vague and leading:**

> Run simulations showing that the threshold is 2.3 and write up the result.

This prompt already assumes the conclusion. It does not identify the model,
files, parameter range, output, uncertainty, or checks.

**Better:**

> **Goal:** Investigate whether our simulations give evidence for a transition
> near parameter value 2.3. **Context:** The model and observable are defined in
> `AI/PROJECT.md`; our proposed parameter range, graph sizes, repetitions, and
> seed rule are in `EXP-003` in `AI/EXPERIMENTS.md`. **Our plan:** Simulate each
> parameter value independently, plot the observable against the parameter,
> and compare several graph sizes. First criticize this plan and point out
> possible finite-size or measurement problems. **Desired deliverable:** Then
> produce a clear Python script, a table of summary results, one labelled plot,
> and a short neutral interpretation. **Constraints:** Work only in
> `analysis/simulation.py` and `results/`; do not edit the report or claim that
> the threshold is 2.3 unless the evidence supports that statement. A negative
> or inconclusive finding is acceptable. **Done when:** The code runs with a
> recorded seed, reproduces a small known case, reports uncertainty across
> repetitions, and saves the data used for the plot.

Long prompts do not have to use these labels, but the information should be
easy to find. For a small task, one or two precise sentences may be enough.

It is fine to ask AI to improve your prompt:

> Turn the draft below into a precise research prompt. Preserve our goal and
> choices. List ambiguities for us to decide instead of silently deciding them.

Review the improved prompt before sending it.

### Asking for proof help

Choose the level of help explicitly: questions, hint, possible approaches,
joint derivation, proof audit, or complete proof.

Example:

> We want to prove `PRF-004`. Our attempted argument is in [file/section] and
> our assumptions are [...]. First act as a proof checker: find the first gap
> or counterexample without editing the report. If the approach can be repaired,
> explain the smallest repair. Do not replace it with a different proof unless
> you present that as an option. We may later ask you to complete the proof.

If you request a complete proof, record that in the prompt log and mark its
origin in `PROOF_STATUS.md`. The group must still check every step.

### Asking for code or simulation help

Example:

> We want to estimate [observable] for [model]. Our planned sizes, parameter
> range, repetitions, controls, and seed rule are recorded in `EXP-003`.
> Critique that plan first. Then write clear Python code in [file]. Validate it
> on a small case with an exact answer, report uncertainty, and do not claim an
> asymptotic law from finite-size evidence alone.

Formal unit tests are welcome but not compulsory. Exact small cases,
assertions, boundary cases, repeated runs, and independent calculations are
often enough for a short mathematical project.

### Asking for source help

Example:

> Find a source for [precise claim]. Give the exact theorem, section, or page
> when possible. Treat search results as leads until we open the source. State
> clearly if the source proves only a weaker or differently formulated result.

Public arXiv papers may be provided to the AI. Do not upload restricted papers,
restricted datasets, personal data, API keys, or confidential material.

### Asking for report edits

Name the editing mode from `AGENTS.md`:

- **AUDIT:** comments only;
- **LOCAL EDIT:** only the named passage; or
- **STRUCTURAL REVISION:** a wider plan, approved before editing.

Keep definitions and theorem statements formal. Put motivation, interpretation,
and conversational explanation in the surrounding prose, not inside theorem
environments.

## Tell the AI to maintain the records

At the start of a session, ask the AI to read only the relevant context:

> Read `AGENTS.md`, `AI/PROJECT.md`, `AI/STATUS.md`, and the records relevant to
> this task. Check the branch and working tree. Do not edit yet. Summarize the
> current task and any unresolved choice we need to make. Do not switch
> branches, create a worktree, commit, push, merge, or open a pull request.

Near the end, use:

> Before finishing, list the checks you ran and unresolved issues. Propose
> concise updates to the relevant `AI/` records and create or update this
> session's prompt record. Do not change `PROJECT.md` unless a durable project
> fact changed. Do not revise earlier prompt records; propose a dated correction
> if one is needed. Let us review the wording before we commit it in GitHub
> Desktop.

The AI may help maintain the files, but a student reviews the changes. An audit
trail is useful only when it reflects what actually happened.

## Manage context, compaction, and handoffs

An AI chat has a limited context window: it cannot keep every earlier message,
file, and tool output equally visible forever. When a Codex chat becomes long,
Codex may **compact** it automatically by replacing older conversation with a
shorter summary. This is normal.

You can usually stay in the same chat and let automatic compaction happen when:

- you are still working toward the same coherent outcome;
- the branch and files in scope have not changed;
- the AI is still following the current plan and constraints; and
- durable facts and decisions are already recorded in the repository.

Compaction is convenient, but it is not project memory or an audit record. A
summary can omit a detail. Important assumptions, decisions, failed attempts,
sources, and next steps therefore belong in the relevant `AI/` files. The
material prompts still belong in the session's file under `AI/PROMPTS/`.

Start a fresh chat when:

- the current task is complete and you begin a different task;
- a branch is merged and you start work on a new branch;
- another student takes over;
- the conversation has mixed several unrelated problems; or
- the AI repeatedly loses the current goal, revives rejected approaches, or
  relies on an outdated version of a file.

Before changing chats or handing the work to another student, update
`AI/STATUS.md` with the current goal, branch, completed work, open questions,
unverified claims, and the next concrete action. Update `DECISIONS.md`,
`ATTEMPTS.md`, `SOURCES.md`, or the relevant project-type module only when that
session changed them. This is why `STATUS.md` is the handoff; a separate
handoff file is normally unnecessary.

In the new chat, use the start-of-session prompt above. Ask the AI to read the
repository records rather than asking it to trust a pasted summary of the old
chat.

For example, begin a new chat with:

> We are continuing work on **[task or desired outcome]**. Before doing any
> substantive work, identify the repository, current branch, and any
> uncommitted changes. Read `AGENTS.md`, `AI/PROJECT.md`, and `AI/STATUS.md`.
> Then read only the entries referenced there that are relevant to this task in
> `AI/DECISIONS.md`, `AI/ATTEMPTS.md`, `AI/SOURCES.md`, and the relevant
> project-type module. Summarize the current goal, completed work, accepted
> decisions, failed or inconclusive approaches, unverified claims, and next
> proposed action. Point out any conflicts or missing information. Do not edit
> files yet. Do not create or switch branches, create a worktree, commit, push,
> merge, or open a pull request. Wait for us to state or confirm our plan and
> specific request.

Replace the bracketed text before sending the prompt. You do not normally need
to ask the new chat to read every prompt record or the entire chat history;
open a particular prompt record only when its details matter for the new task.

### Keep context useful without counting tokens

Students do not need to monitor or calculate token counts. Long, irrelevant
context can make an AI less focused and, depending on the service and account,
may also use more of the available allowance. Exact limits and charging models
can change. The practical habits are simple:

- keep one coherent task per chat;
- point to repository files instead of repeatedly pasting the same text;
- provide the relevant paper pages, data description, error, or output rather
  than everything available;
- keep `PROJECT.md` and `STATUS.md` concise; and
- start a new chat when the desired outcome genuinely changes, not merely
  because the conversation has become long.

If you use Codex CLI, `/compact` can request a summary of earlier context
manually. In Codex Desktop, it is normally enough to let automatic compaction
work. After compaction, briefly check that the AI still has the right goal,
constraints, and open questions before accepting substantial new work.

## What belongs in a prompt record?

Use one file per substantial working session under `AI/PROMPTS/`. Include:

- the initial student prompt;
- follow-up prompts that changed the result;
- what the AI contributed;
- what the group accepted, rejected, or modified;
- how the group checked it; and
- the related files, record IDs, commit, or pull request.

You do not need to log every spelling question. You do need to log an
AI-generated proof, research plan, result-producing script, data transformation,
source choice, interpretation, figure, table, or substantial report passage.

## Weekly AI-audit checkpoint

Commit and push a prompt record at the end of the session whenever practical.
In all cases, do not let uncommitted or unpushed prompt records accumulate for
more than one week.

Once each week in which the group used AI substantially:

1. Check that every substantial AI session has its own record in `AI/PROMPTS/`.
2. Review the records and the work they describe.
3. Commit every outstanding record on the branch containing the related work.
4. Push the branch to GitHub. The work does not have to be finished or merged.
5. Open the latest relevant commit on GitHub and submit its link through the
   course's learning system. If several active branches contain new records,
   submit one link for each of them.
6. Do not force-push, delete, or rewrite history behind a submitted checkpoint.

After a prompt record has been committed and pushed, preserve the earlier text.
If it is incomplete or incorrect, add a dated correction at the bottom or make
a new prompt record that links to it. The learning-system submission supplies
an external date for the checkpoint; the readable Markdown files and Git
history remain the main audit trail.

## A good end-of-session checklist

- [ ] Did we understand and review every accepted change?
- [ ] Did we compile the report or run the relevant code?
- [ ] Did we label unverified claims honestly?
- [ ] Did we record failed or inconclusive work that matters?
- [ ] Did we verify citations against the actual source?
- [ ] Does `STATUS.md` give the next student or fresh AI chat a clear handoff?
- [ ] Did we add the prompt record when the AI materially influenced the work?
- [ ] Have all prompt records been committed and pushed since the last weekly
      AI-audit checkpoint?
- [ ] Is the branch small enough for a group member to review?

## At the end of the project

1. Make sure every report claim has the correct status and source.
2. Reproduce the important figures and tables from a clean checkout if
   possible.
3. Check that the final code, data description, seeds, and software versions
   are present.
4. Complete `AI/AI_USE_SUMMARY.md`.
5. Merge the final reviewed pull requests into `main` on GitHub.
6. In GitHub Desktop, return to `main` and pull the final version.
7. Confirm that the instructor still has access to the repository so the full
   Git and prompt history can be audited.

## Learn more

- [Official Codex prompting best practices](https://learn.chatgpt.com/guides/best-practices)
- [How Codex uses `AGENTS.md`](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
- [Codex Local and Worktree modes](https://learn.chatgpt.com/docs/environments/modes)
- [GitHub Desktop workflow](https://docs.github.com/en/desktop/overview/about-github-desktop)
- [How Claude Code uses `CLAUDE.md`](https://code.claude.com/docs/en/memory)
- [The Turing Way: reproducible research](https://book.the-turing-way.org/reproducible-research/reproducible-research/)
- [The Turing Way: research compendia](https://book.the-turing-way.org/reproducible-research/compendia/)
