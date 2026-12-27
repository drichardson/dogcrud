# Maintainers Guide

This package is developed using [uv](https://docs.astral.sh/uv/) and
[Task](https://taskfile.dev). Install both:

```sh
brew install uv go-task  # macOS
```

## Common tasks

Use `task` for day-to-day development (defined in `Taskfile.dist.yaml`):

```sh
task test                        # run tests (with coverage)
task typecheck                   # type checking
task lint                        # check formatting and lint
task format                      # auto-format code
task check                       # run all checks (lint + typecheck + test)
task install-git-hooks           # install pre-push hook (recommended for new contributors)
task version-bump -- patch       # bump patch version (e.g. 1.10.0 -> 1.10.1)
task version-bump -- minor       # bump minor version (e.g. 1.10.0 -> 1.11.0)
task version-bump -- major       # bump major version (e.g. 1.10.0 -> 2.0.0)
```

You can create a local `Taskfile.yaml` to override or extend tasks for your
own environment — it is gitignored.

## Some `uv` commands you will use

- `uv build` - build source and wheel distributions
- `uv run pytest` - run tests
- `uv run nvim` - open NeoVim in the development environment without activating a shell
- To clear out your environment, `rm -rf .venv`
- `uv run ruff format && uv run ruff check` - format and lint code


### Example session

```console
$ uv run dogcrud
Usage: dogcrud [OPTIONS] COMMAND [ARGS]...
```

## Updating `pyproject.toml`

When changing dependencies in `pyproject.toml`, run `uv lock` afterward to keep
`uv.lock` in sync. Commit both files together.

```sh
uv lock
git add pyproject.toml uv.lock
```

To bump the package version use `task version-bump` — it updates both files in one step:

```sh
task version-bump -- minor
git add pyproject.toml uv.lock
```

## Updating GitHub Actions

Workflow action dependencies are pinned by `.github/workflows/actions.lock`, generated
by [`gh actions-lock`](https://github.com/github/gh-actions-lock). Never edit it by hand.

```sh
gh extension install github/gh-actions-lock  # one time
gh actions-lock                              # pin new refs and update the lockfile
gh actions-lock --verify                     # check without writing
```

By default `gh actions-lock` narrows a newly pinned partial ref (`@v4`) to the latest
full semver tag (`@v4.4.0`). Pass `--no-narrow` when onboarding so workflows keep
major-version refs while the lockfile pins the commits; already-locked refs are not
narrowed.

`Require lockfile` in Settings → Actions → Policies enforces that every workflow is
covered. A workflow that isn't listed in the lockfile won't run, so run
`gh actions-lock` after adding a workflow or an action reference.

Dependabot keeps the lockfile current through the `github-actions` ecosystem in
`.github/dependabot.yml`: it bumps the action refs and regenerates the matching
lockfile entries in the same PR. It does not onboard workflows that have no lockfile
entries yet, so run `gh actions-lock` locally in that case.

## Publishing

To publish a release to [PyPI](https://pypi.org/project/dogcrud/):

1. Create a PR to bump the version using `task version-bump -- minor` (or `patch`/`major`).
   Commit both `pyproject.toml` and `uv.lock` together.
2. Merge the PR to main
3. Go to [releases](https://github.com/drichardson/dogcrud/releases).
4. Draft a new release.
5. Create a new tag that matches the version in `pyproject.toml`.
6. Press _Generate release notes_.
7. Publish release
