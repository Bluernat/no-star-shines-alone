# Session: repository scaffold

- **Date:** 2026-10-08
- **Participating student:** Davide
- **AI tool and interface:** Claude Code, desktop app
- **Visible model name:** Sonnet 5 (claude-sonnet-5)
- **Branch:** main
- **Files affected:** `README.md`, `AI/PROJECT.md`, `AI/STATUS.md`,
  `AI/SOURCES.md`, `AI/DATA.md` (removed), `code/`, `report/`, `results/`
  (created, empty), plus the unmodified template files copied in from
  `student-repository-template`.
- **Purpose:** set up the shared repository from the course's AI-assisted
  project template so Bernat, Davide, and Ian can start working together.

## Initial prompt (paraphrased)

Davide asked Claude Code to set up a shared GitHub repository for the WI4465
Project 1 group, using the course-supplied `student-repository-template.zip`
once it was found, and shared the project handout (`project-sheet.pdf`)
earlier in the conversation.

## What the AI contributed

- Created the GitHub repo setup instructions and (after the student created
  the empty repo on GitHub) cloned it locally.
- Copied the template's common files (`AGENTS.md`, `CLAUDE.md`, `.gitignore`,
  the `AI/` records, the `instructions-*.md` guides) into the repository root.
- Chose and removed the unused `DATA.md` optional module, keeping
  `EXPERIMENTS.md` and `PROOF_STATUS.md`, per the student's explicit choice.
- Filled in `AI/PROJECT.md` (research question, planned contribution, scope,
  conventions) and `AI/STATUS.md` (handoff) directly from the content of
  `project-sheet.pdf`, which the AI had already read.
- Pre-populated `AI/SOURCES.md` with `LEAD`-status entries for the six papers
  cited in the project sheet, with citations taken directly from the PDF.
- Created `code/`, `report/`, `results/` as empty working directories, and a
  top-level `README.md`.

## What the group accepted, rejected, or modified

- Not yet reviewed by Bernat or Ian. Davide should review this commit's diff
  in GitHub Desktop (or `git diff`) before the group relies on it, especially
  the wording in `AI/PROJECT.md`'s "Research question" and "Scope" sections,
  which the AI phrased from the project sheet rather than from a group
  discussion.

## How this was checked

- No mathematical or computational claims were made in this session; nothing
  here requires proof or simulation verification. The factual content (paper
  titles, authors, equation (2), the project's own section structure) was
  taken directly from `project-sheet.pdf`, not invented.

## Related commit / pull request

- To be added after this is committed and pushed to `main`.
