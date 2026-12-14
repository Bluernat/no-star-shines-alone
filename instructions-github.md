# GitHub Desktop and VS Code for beginners

You do not need to learn Git commands for this project. GitHub Desktop gives
you buttons for the normal version-control work, while VS Code is where you
write and run the project.

## Four names that are easy to mix up

- **Git** is the version system working underneath the apps.
- **GitHub** is the website that stores the shared copy and pull requests.
- **GitHub Desktop** is the app you use for branches, commits, pulling, and
  pushing.
- **VS Code** is the editor you use for LaTeX, Markdown, and Python.

Codex Desktop is a separate AI workspace. It can read and edit the same local
folder, but in this course workflow GitHub Desktop manages the version history.

## Six words you need

- A **repository** is the project folder together with its recorded history.
- `main` is the accepted, shareable version of the project.
- A **branch** is a temporary workspace for one task.
- A **commit** is a named checkpoint.
- **Pull** downloads changes made by other group members; **push** uploads your
  commits.
- A **pull request** asks the group to review and merge a branch into `main`.

That is enough vocabulary for the normal workflow.

## First-time setup

1. Install [GitHub Desktop](https://desktop.github.com/).
2. Sign in with your own GitHub account.
3. Install [VS Code](https://code.visualstudio.com/download).
4. In GitHub Desktop settings, choose VS Code as the external editor.

Each student uses their own account. Do not share passwords or work under one
group login.

GitHub Desktop is officially available for Windows and macOS. On Linux, use VS
Code's Source Control view or command-line Git to follow the same workflow.

## Clone the group repository

Cloning makes a local copy connected to GitHub.

1. Accept the repository invitation on GitHub.
2. Open GitHub Desktop.
3. Select **File → Clone repository**.
4. In the **GitHub.com** tab, choose the group repository.
5. Choose a location on your computer and select **Clone**.
6. Select **Repository → Open in Visual Studio Code**.

Always open the whole repository folder, not just one `.tex` or `.py` file.

## What you will see in GitHub Desktop

At the top:

- **Current repository** tells you which project is open.
- **Current branch** tells you whether you are on `main` or a task branch.
- **Fetch origin**, **Pull origin**, or **Push origin** keeps the local folder
  and GitHub copy in step.

On the left:

- **Changes** lists files changed since the last commit.
- **History** shows earlier commits on the current branch.

Click a changed file to see its **diff**. Green lines were added and red lines
were removed. Review this diff before every commit, especially after AI-assisted
editing.

## Your normal work routine

### 1. Start from an up-to-date `main`

1. In GitHub Desktop, select **Current branch → main**.
2. Select **Fetch origin**.
3. If the button changes to **Pull origin**, select it.
4. Check that the **Changes** list is empty or that you understand every listed
   change.

Do not begin a new task on top of unexplained changes.

### 2. Create a task branch

1. Select **Current branch → New branch**.
2. Make sure the new branch is based on `main`.
3. Give it a name describing one job, such as:

```text
theory/check-lemma-2
simulation/finite-size-threshold
data/document-preprocessing
writing-methods-section
```

One branch should contain one piece of work that another student can review.

### 3. Open the project tools

- From GitHub Desktop, select **Repository → Open in Visual Studio Code**.
- In Codex Desktop, open the same repository folder and choose **Local** mode.

Do not use a Codex worktree for the beginner workflow. Do not ask Codex to
switch branches, commit, push, merge, or create a pull request. Let GitHub
Desktop handle those actions.

### 4. Edit and save

Write in VS Code or ask Codex to make an agreed change. Save the files. Avoid
manually editing a file while Codex is actively changing that same file.

Return to GitHub Desktop. The changed files will appear automatically. Click
each important file and inspect its diff. Keep only changes the group
understands and wants.

### 5. Commit a checkpoint

In GitHub Desktop:

1. Use the checkboxes to include the files that belong together.
2. Enter a short summary beginning with a verb, for example
   `Check second-moment lemma` or `Add finite-size comparison`.
3. Add a longer description only if it helps explain why the change was made.
4. Select **Commit to BRANCH-NAME**.

Make small, meaningful commits. A commit called `stuff` is hard to audit later.

### 6. Push the branch

Select **Publish branch** the first time, or **Push origin** after later
commits. This sends the commits to GitHub but does not merge them into `main`.

Push at the end of a work session so the other group members can see the work.

### Copy a link for the weekly AI-audit checkpoint

After committing and pushing the week's prompt records:

1. Select **Repository → View on GitHub** in GitHub Desktop.
2. On GitHub, check that you are viewing the branch containing the new records.
3. Open that branch's commit history.
4. Open the latest commit that contains the prompt records and related work.
5. Copy the web page address and submit it through the course's learning
   system.

If several active branches contain new prompt records, submit one commit link
for each branch. The branch does not have to be merged before you make a
checkpoint. If the repository is private, the instructor must already have
collaborator access to open the link.

### 7. Open a pull request

After pushing, select **Preview Pull Request** or **Create Pull Request** in
GitHub Desktop. Your browser will open GitHub.

In the description, state:

- what changed;
- why it changed;
- what was checked;
- what is still uncertain; and
- which `AI/` record or prompt log is relevant.

Ask another group member to review the **Files changed** tab. They can comment,
request changes, or approve the pull request.

### 8. Merge and return to `main`

After review, merge the pull request on GitHub and delete the merged branch
there. Then return to GitHub Desktop:

1. select **Current branch → main**;
2. select **Fetch origin** and then **Pull origin**; and
3. check that the merged changes are present.

Now create the next task branch from the updated `main`.

## Working together without chaos

- Every active branch has one owner.
- Tell the group which file or report section you are editing.
- Avoid two people changing the same lines at the same time.
- Keep branches small and short-lived.
- Push regularly, but merge only reviewed work.
- Keep `main` in a working, shareable state.
- Do not keep copies called `final`, `final2`, and `really-final`. The commit
  history already stores earlier versions.
- Do not commit generated clutter, large raw datasets, passwords, API keys, or
  restricted information.

## If GitHub Desktop reports a conflict

A conflict means that two branches changed the same part of a file and the app
cannot choose between them. It does not mean the work is lost.

1. Stop and tell the group which branches and files are involved.
2. Do not choose a version at random.
3. Use **Open in Visual Studio Code** to inspect the conflicting sections.
4. Decide together what the final content should be.
5. Save the resolved file, compile or run it, and review the diff in GitHub
   Desktop.
6. Complete the merge and commit only after the group understands the result.

If you are unsure, ask a group member, teaching assistant, or Codex to explain
the visible repository state before clicking anything destructive. A screenshot
of GitHub Desktop's current repository, branch, and Changes list is often
enough. Never share passwords or tokens.

Do not use **Force push**, discard a large set of changes, or delete an
unmerged branch unless you understand exactly what will be lost.

## Ten-minute practice before real work

On a practice branch:

1. Add one sentence to the `README` in VS Code.
2. Review the diff in GitHub Desktop.
3. Commit and push it.
4. Open a pull request.
5. Ask a teammate to comment or approve.
6. Merge it on GitHub.
7. Return to `main` in GitHub Desktop and pull the merged version.

If every group member can do this once, the real project will be much easier.

## If Codex says Git is unavailable

GitHub Desktop includes what it needs for its own work, but Codex may sometimes
need Git to be installed separately before it can show repository changes. If
that happens, install [Git](https://git-scm.com/downloads), restart Codex, and
continue using GitHub Desktop. You still do not need to type Git commands.

## Friendly tutorials and videos

- [GitHub Desktop's first-repository tutorial](https://docs.github.com/en/desktop/overview/creating-your-first-repository-using-github-desktop)
  covers creating, editing, committing, and pushing with the graphical app.
- [Managing branches in GitHub Desktop](https://docs.github.com/en/desktop/making-changes-in-a-branch/managing-branches-in-github-desktop)
  shows how to create, publish, switch, and delete branches.
- [Creating a pull request from GitHub Desktop](https://docs.github.com/en/desktop/working-with-your-remote-repository-on-github-or-github-enterprise/creating-an-issue-or-pull-request-from-github-desktop)
  explains the review handoff to GitHub.
- [VS Code introduction videos](https://code.visualstudio.com/docs/getstarted/introvideos)
  give a short tour of the editor.
- [GitHub Hello World](https://docs.github.com/en/get-started/using-github/hello-world)
  explains the ideas behind repositories, branches, commits, and pull requests.
- [The Turing Way's beginner GitHub guide](https://book.the-turing-way.org/collaboration/github-novice/)
  explains GitHub in a research setting.
