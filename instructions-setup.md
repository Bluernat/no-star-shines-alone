# Set up your project

This guide gets your group from an empty GitHub account to a working project.
You do not need to use the Git command line. Three desktop applications handle
the normal work:

- **VS Code** is where you edit LaTeX, Python, and Markdown files.
- **GitHub Desktop** keeps versions, branches, and the shared GitHub copy.
- **Codex Desktop** is the AI workspace that can read and edit the project.

Git works underneath GitHub Desktop, but you do not need to type Git commands.

## What you need

Every group needs:

1. a [GitHub account](https://github.com/signup) for each student;
2. [GitHub Desktop](https://desktop.github.com/);
3. [Visual Studio Code](https://code.visualstudio.com/download);
4. access to Codex in the ChatGPT desktop app;
5. a way to compile LaTeX; and
6. [Python 3](https://www.python.org/downloads/) if the project contains code,
   simulations, or data analysis.

Do not share GitHub or AI passwords. Each group member should use their own
account.

GitHub Desktop is officially available for Windows and macOS. A Linux user can
use VS Code's Source Control view or command-line Git instead and follow the
same branch-and-review workflow.

## Step 1: choose your LaTeX route

### Route A: compile locally in VS Code

This route works best with GitHub Desktop and Codex because all files stay in
the same folder.

Install one LaTeX distribution:

- **Windows:** [Basic MiKTeX](https://miktex.org/howto/install-miktex)
- **macOS:** [BasicTeX or MacTeX](https://www.tug.org/mactex/). BasicTeX is the
  smaller download; extra packages may need to be installed later.
- **Linux:** install TeX Live using your distribution's package manager; see
  the [TeX Live guide](https://www.tug.org/texlive/doc/texlive-en/texlive-en.html).

Then install the
[LaTeX Workshop extension](https://marketplace.visualstudio.com/items?itemName=James-Yu.latex-workshop)
in VS Code. The extension is the editor interface; it does not replace the
LaTeX distribution.

Open a small `.tex` file in VS Code and use LaTeX Workshop to build it. If a PDF
appears, the setup works.

### Route B: use Overleaf

[Overleaf](https://docs.overleaf.com/getting-started/how-do-i-use-overleaf) can
compile LaTeX in the browser, so there is nothing to install. This is a useful
fallback if local LaTeX is difficult to set up.

GitHub must still contain the current report source. At the end of an Overleaf
session, copy or download the changed source files into the current project
folder. Use a short-lived branch in GitHub Desktop, review the changes there,
and commit them. Do not rely on Overleaf's history as a replacement for the
GitHub record. Avoid editing the same report section in Overleaf and locally at
the same time.

New to LaTeX? Try
[Learn LaTeX in 30 minutes](https://www.overleaf.com/learn/latex/Learn_LaTeX_in_30_minutes).

## Step 2: install the desktop applications

### GitHub Desktop

Install [GitHub Desktop](https://desktop.github.com/) and sign in with your own
GitHub account. In its settings, choose **Visual Studio Code** as the external
editor.

GitHub Desktop will handle the routine version-control actions: create or clone
a repository, fetch and pull changes, create branches, review changed files,
commit, push, and start pull requests.

### Visual Studio Code

Open the Extensions view in VS Code and install only what you need:

- **LaTeX Workshop** for `.tex` files; and
- **Python**, published by Microsoft, for Python projects.

You do not need the Codex VS Code extension for this workflow because Codex
runs in its desktop application.

### Codex Desktop

Open the ChatGPT desktop app and select **Codex**. Add the local repository
folder as a project. For this beginner workflow, choose **Local** so Codex works
directly in the same folder that VS Code and GitHub Desktop use.

Do not choose **Worktree** at first. Worktrees are useful for parallel advanced
work, but they create another checkout and make the branch structure harder to
see in GitHub Desktop.

Use GitHub Desktop—not Codex—to create branches, commit, push, and open pull
requests. Codex may show these controls, but using one application for version
control is less confusing.

Official help:

- [GitHub Desktop getting started](https://docs.github.com/en/desktop/overview/creating-your-first-repository-using-github-desktop)
- [Codex environment modes](https://learn.chatgpt.com/docs/environments/modes)
- [Codex local projects](https://learn.chatgpt.com/docs/environments/local-environment)

### Anthropic alternative

If your group uses Claude instead, install
[Claude Code in VS Code](https://code.claude.com/docs/en/vs-code). Claude Code
reads `CLAUDE.md`; the supplied `CLAUDE.md` imports `AGENTS.md`, so it receives
the same project rules. You need Codex Desktop or Claude Code, not both.

## Step 3: create and publish the repository

One group member should:

1. Open GitHub Desktop and select **File → New repository**.
2. Give the repository a clear name, for example
   `random-graphs-project-group-12`.
3. Choose a location on the computer and select **Initialize this repository
   with a README**.
4. Select **Create repository**.
5. Select **Publish repository**.
6. Leave **Keep this code private** selected, unless the course explicitly asks
   for a public repository.
7. In GitHub Desktop, select **Repository → View on GitHub**.
8. On GitHub, open **Settings → Collaborators** and invite every group member.
   If the repository is private, also invite the instructor at the beginning
   of the project so that weekly AI-audit checkpoint links can be inspected.

Never put API keys, passwords, restricted data, or personal information in the
repository. Public papers and approved open datasets are fine, but a public
download page does not automatically mean that every reuse is allowed. Record
the dataset licence or terms in `AI/DATA.md`.

Official help:

- [Create and publish with GitHub Desktop](https://docs.github.com/en/desktop/overview/creating-your-first-repository-using-github-desktop)
- [Invite collaborators](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/inviting-collaborators-to-a-personal-repository)

## Step 4: copy this starter pack

Copy the **contents** of `student-repository-template` into the root of your new
repository. `AGENTS.md` should sit beside your `README`, not inside another
`student-repository-template` folder.

Keep these common files:

```text
AGENTS.md
AI/PROJECT.md
AI/STATUS.md
AI/DECISIONS.md
AI/ATTEMPTS.md
AI/SOURCES.md
AI/AI_USE_SUMMARY.md
AI/PROMPTS/
```

The starter pack also contains `.gitignore`. Keep this file. It tells GitHub
Desktop to leave common temporary LaTeX files, Python caches and virtual
environments, and operating-system clutter out of the repository. It does not
delete those files from your computer. It also does not hide the important
project files: commit your LaTeX source, final report PDF, Python code, figures,
Markdown records, and any data that you are permitted and expected to share.

Because its name starts with a dot, `.gitignore` may be hidden in some file
browsers. It will still work after you copy the complete starter pack.

Choose the optional module or modules that match your work:

- mainly theoretical: `AI/PROOF_STATUS.md`;
- mainly simulation-based: `AI/EXPERIMENTS.md`;
- mainly data-driven: `AI/DATA.md`;
- genuinely hybrid: at most two relevant modules in most cases.

Delete unused optional modules or write `Not used for this project` at the top.
The point is useful documentation, not filling in every template.

Fill in `AI/PROJECT.md` and `AI/STATUS.md` together before research begins.

## Step 5: make the first project commit

Return to GitHub Desktop. It will show the files you copied or edited:

1. Review the changed-file list and click important files to inspect them.
2. Enter a summary such as `Set up project repository`.
3. Select **Commit to main**.
4. Select **Push origin**.

The starter pack is now part of the shared GitHub history.

## Step 6: let every group member clone the repository

After accepting the invitation, each other group member should:

1. Open GitHub Desktop and select **File → Clone repository**.
2. Choose the repository from the **GitHub.com** list.
3. Choose a local folder and select **Clone**.
4. Select **Repository → Open in Visual Studio Code**.

Always open the whole repository folder, not just one `.tex` or `.py` file.

## Step 7: connect Codex to the same folder

In Codex Desktop:

1. Add or open the repository folder as a local project.
2. Select **Local** as the environment.
3. Check that the branch shown by Codex matches GitHub Desktop.
4. Start with this prompt:

> Read `AGENTS.md`, `AI/PROJECT.md`, and `AI/STATUS.md`. Do not edit anything.
> Summarize the project rules in six bullets and tell us the next student-owned
> decision. Do not switch branches, create a worktree, commit, push, or open a
> pull request; we manage those actions in GitHub Desktop.

Check the answer against the files. If Codex did not see `AGENTS.md`, make sure
you opened the repository root rather than a subfolder.

## Step 8: check the setup

- GitHub Desktop shows the correct repository and `main` branch.
- GitHub Desktop shows no uncommitted changes after the first push.
- If the repository is private, the instructor has collaborator access.
- **Repository → Open in Visual Studio Code** opens the correct folder.
- Codex Desktop opens the same folder in **Local** mode.
- The report compiles in VS Code or Overleaf.
- If the project uses Python, a small Python file runs successfully.

If Codex cannot display repository changes or reports that Git is unavailable,
install [Git](https://git-scm.com/downloads) as a background dependency and
restart Codex. You still do not need to use Git from the terminal.

## Optional improvements later

Do these only when they become useful:

- create a Python virtual environment and a `requirements.txt` file;
- add a script that reproduces every final figure;
- add automated checks for code or LaTeX compilation;
- record exact software versions used for final results; or
- archive a final release of the repository.

For the larger idea of a reproducible research repository, see
[The Turing Way's guide to reproducible research](https://book.the-turing-way.org/reproducible-research/reproducible-research/).
