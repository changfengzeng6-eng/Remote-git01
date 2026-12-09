# Remote-git01

## My First Pull Request
This is my first GitHub PR practice.

## Project Introduction

Remote-git01 is a practice project for learning Git, GitHub, and Pull Requests (PRs). Use it to practice tracking changes locally, publishing a branch to GitHub, and proposing changes for review.

## Development Workflow

1. **Branch.** Switch to `main`, pull the latest changes, and create a feature branch such as `feature/readme-update`.
2. **Commit.** Make your changes, check them with `git status` and `git diff`, then stage the intended files and commit with a descriptive message.
3. **Push.** Push your feature branch to GitHub. Set the upstream on the first push so subsequent pushes can use `git push`.
4. **Pull Request.** Open a PR on GitHub from the feature branch into `main`. Describe the changes and why you made them. If reviewers request updates, commit and push them to the same branch to update the PR.
5. **Merge.** Once the PR is approved and any required checks pass, merge it on GitHub. Switch to your local `main` branch and pull to sync the merged changes.

## Common Commands

### Git

| Command | Purpose |
| --- | --- |
| `git clone <repository-url>` | Create a local copy of a repository. |
| `git switch main` | Switch to the local `main` branch. |
| `git pull` | Fetch and integrate changes from the current branch's upstream. |
| `git switch -c feature/readme-update` | Create and switch to a new feature branch. |
| `git status` | Show the current branch and the state of changed files. |
| `git diff` | Review unstaged changes to tracked files. |
| `git add README.md` | Stage the README changes for the next commit. |
| `git diff --staged` | Review staged changes before committing. |
| `git commit -m "Update README"` | Record the staged changes in a local commit. |
| `git log --oneline` | View a compact commit history. |
| `git push -u origin feature/readme-update` | Publish the feature branch and set its upstream. |
| `git push` | Push new commits on the current feature branch to its upstream. |

### GitHub CLI

| Command | Purpose |
| --- | --- |
| `gh auth login` | Sign in to GitHub for CLI operations. |
| `gh pr create --base main` | Open a PR from the current pushed branch into `main`. |
| `gh pr list` | List the repository's open PRs. |
| `gh pr view` | View the PR associated with the current branch. |
| `gh pr checks` | Show the status of checks for the current branch's PR. |
| `gh pr merge` | Merge the current branch's PR when GitHub permits it. |
