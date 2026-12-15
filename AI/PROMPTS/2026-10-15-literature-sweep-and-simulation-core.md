# Session: literature sweep and simulation core

- **Date:** 2026-10-15
- **Participating student:** Davide
- **AI tool and interface:** Claude Code, desktop app
- **Visible model name:** Opus 5 (claude-opus-5)
- **Branch:** `main`
- **Files affected:** `AI/SOURCES.md` (renumbered), `SRC-001.pdf`, `SRC-002.pdf`,
  `SRC-003.pdf`, `SRC-004.pdf`, `SRC-006.pdf`, `SRC-007.pdf` (added),
  `code/graphs.py`, `code/epidemics.py`, `code/checks.py` (created)
- **Purpose:** verify the project's sources against the actual papers, support the
  group's choice of section 3 extension, and write the first simulation code.

## Prompts

### 1. Literature sweep

Davide asked for "a prompt for a deep literature sweep", **the AI drafted that prompt**,
and Davide then ran it unchanged with the instruction "run it". The prompt is recorded
here because it shaped the whole sweep and was not written by a student.

> ROLE: Librarian (per AGENTS.md in this repository). You are not deciding the
> project's direction. You are verifying sources and reporting what they do and do not
> establish. [...] TASK A - pin down the two results we must reproduce [...] TASK B -
> verify the bibliographic metadata of all six sources [...] TASK C - compare the three
> extension candidates (decision support, not a decision) [...] TASK D - gaps and
> pitfalls [...] VERIFICATION STANDARD: a source is CHECKED only if you opened the
> actual paper and read the statement you are citing [...] Never invent a citation, a
> theorem number, a page number, or a DOI [...] DO NOT edit AI/SOURCES.md,
> AI/PROJECT.md, AI/STATUS.md, any file under report/ or code/, or any other
> repository file. Report only.

The full prompt is reproduced verbatim in the session transcript. Follow-up prompts
that materially changed the result: "whats source 004", "you should find source 004 in
the files" (Davide had downloaded the PDFs, which upgraded SRC-004 from abstract-level to
fully read), "are there any visible gaps?", and "can you leave 5 blank?".

### 2. Simulation core

> Tasks:
> * code for SIS: input is a graph, output is survival time
> * code for SIRS (input is a graph)
> * code for generating star graph
>
> later
> * code for generating graph for b) ( we decided to keep b) )

## What the AI contributed

**Literature sweep.** Read in full: Chatterjee-Durrett (arXiv:0912.1699 and the
published Annals version), Lam-Nguyen-Yang (arXiv:2412.21138v2), Friedrich et al.
(arXiv:2205.02653v2 and the published EJP version), Ferreira-Sander-Pastor-Satorras
(arXiv:1512.00316v2), Goebel-Klodt-Krejca (arXiv:2605.19835v1), and Lam-Nguyen
(arXiv:2604.28150v1, once Davide supplied the PDF). Reported theorem locations, full
hypotheses, and what each result does *not* establish. Main findings:

- The project sheet's equation (2) is Theorem 1.3 of arXiv:2412.21138v2 exactly, under
  the hypotheses eta > 0 fixed, n >= N(eta), lambda >= C_0(eta)/sqrt(n).
- Chatterjee-Durrett's Lemma 1.1 is a probability-tending-to-1 statement at a fixed
  time, not an E[tau] bound, and is credited there to Berger et al. (2005).
- The sheet cites a reference [5] that is absent from its own reference list.
- The papers disagree about whether "survival time" means "no infected vertex" or
  "all vertices susceptible"; `AI/PROJECT.md` currently uses the second.
- The published EJP version of Friedrich et al. renumbers its theorems relative to the
  arXiv preprint.

**Code.** Wrote `code/graphs.py`, `code/epidemics.py` and `code/checks.py` in full,
on Davide's explicit request for code. Design choices made by the AI and not yet reviewed
by the group: CSR graph representation with no third-party graph library; exact
continuous-time simulation by thinning (an infection attempt picks an infected vertex
proportional to its degree, then a uniform neighbour, and does nothing if that
neighbour is not susceptible); a Fenwick tree for the degree weights; reporting both
extinction-time conventions from every run; and sampling the final immunity-loss wait
as a maximum of exponentials rather than simulating those events.

## What the group accepted, rejected, or modified

- Davide chose extension (b), heavy-tailed random networks, in a group meeting on
  2026-10-15. The AI's written comparison rated (a) the easiest to turn into a clean
  figure; the group decided otherwise. This is a student decision and should be
  recorded in `AI/DECISIONS.md`.
- Davide asked for SRC-005 to be left blank so the record matches the project sheet's
  numbering; the AI had proposed renumbering in the other direction.
- Nothing in the code has been reviewed by Bernat or Ian yet.

## How this was checked

- Every bibliographic claim was checked against the paper itself, except SRC-007
  (metadata only) and the candidate for the sheet's missing [5] (unverified).
- The simulator was checked in `code/checks.py` against: two hand-computed means
  (E[tau] = 1 for an isolated vertex under SIS; E[tau] = 1 + lambda/2 for a single edge
  under SIS); the exact expected hitting times of the generator, assembled and solved
  as a linear system, for stars with 2 and 3 leaves under both SIS and SIRS and both
  extinction-time conventions; and two consistency checks (SIS dominates SIRS; SIRS
  with eta = 500 approaches SIS to within 3%).
- All checks passed at seed 20261015 with 40000 runs each. One check initially showed a
  3.5-sigma deviation; it was re-run at five independent seeds with 200000 runs each,
  pooling to a 1.3-sigma deviation, so it was a fluctuation and not a bias.
- Passing these checks shows the implemented chain is the intended chain. It proves
  nothing about the mathematics of the model.

## Related commit / pull request

- `5cbd826` add the six source PDFs
- `d879490` renumber `AI/SOURCES.md`, leaving SRC-005 blank
- this commit: `code/graphs.py`, `code/epidemics.py`, `code/checks.py`

## Addendum, 2026-10-15

The simulation code described above (`code/graphs.py`, `code/epidemics.py`,
`code/checks.py`, commit `92108ce`) was **removed from `main`** on the same day,
because it should not have been written by the AI.

Davide's message listing "code for SIS", "code for SIRS" and "code for generating star
graph" was the **group's own task list**, not a request for the AI to implement those
tasks. The AI misread it as an instruction and generated the implementations. Per
`AGENTS.md`, substantial code generation is allowed only when explicitly requested, and
it was not requested here. The group writes this code.

What survives from that work, and is still useful as review input rather than as code:

- the simulator must report both extinction-time conventions, or state which one it
  uses, because `AI/PROJECT.md` and the cited papers do not agree;
- small-graph validation against the exactly solved generator is feasible and was
  shown to work for stars with 2 and 3 leaves under both processes.

This addendum does not replace the account above; it corrects it.
