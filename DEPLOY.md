# Deployment Guide

## Starting a build

Requires Python 3.9 or newer.

Install the package in editable mode:

```bash
pip install -e .
```

Run the tests:

```bash
pytest tests/
```

Run the style check that CI also runs (needs `pip install flake8`):

```bash
flake8 agent_workflow_demo/
```

Build the Docker image:

```bash
docker build -t agent_workflow_demo .
```

Run the tests inside the container (optional). The image's default command is the test suite; it does not start a service:

```bash
docker run --rm agent_workflow_demo
```

## Running the CI Pipeline

The workflow is `.github/workflows/ci.yml`. It runs automatically on:
- Push to the `main` branch
- Pull request targeting the `main` branch

Steps, in order: install the package (`pip install -e .`), run `pytest tests/ -v`, then run `flake8 agent_workflow_demo/`.

There is no manual trigger (`workflow_dispatch`) configured. To re-run, push a commit, open a pull request, or use "Re-run jobs" on the run in the GitHub Actions tab.

`deploy/ci.yml` is a copy of the workflow and must stay byte-identical to `.github/workflows/ci.yml`. A test in `tests/test_build_config.py` fails if they differ, so change both together.

## Releasing the Application

The CI pipeline does not currently build artifacts or create releases. A release is a manual step:

1. Update `version` in `pyproject.toml` (for example `0.1.1`).
2. Merge to `main` and wait for the CI run to be green.
3. Tag the merged commit and push the tag:
   ```bash
   git tag v0.1.1
   git push origin v0.1.1
   ```
4. Create a GitHub Release from that tag (via the GitHub UI).
5. Optionally build a versioned image:
   ```bash
   docker build -t agent_workflow_demo:v0.1.1 .
   ```

## Deploying to Production

This project is a Python library of messaging UI components. It has no long-running service, so "deploying" means installing a tagged version where it is needed.

### Manual Deployment

1. Clone the repository and check out the release tag:
   ```bash
   git clone <repository-url>
   cd agent_workflow_demo
   git checkout v0.1.1
   ```

2. Install the package:
   ```bash
   pip install .
   ```

3. Verify the install by running the tests:
   ```bash
   pip install -r requirements.txt
   pytest tests/
   ```

The package has no runtime dependencies (`pytest` is only needed for testing).

### Automated Deployment

None is configured. If you add one, keep credentials in the platform's secret store (for example GitHub Actions secrets) and never commit them to the repository.

## Rolling Back Changes

To go back to a previous version:

1. Identify the previous stable tag (for example `v0.1.0`):
   ```bash
   git tag --list
   ```
2. Reinstall that version where the package is used:
   ```bash
   git checkout v0.1.0
   pip install .
   ```
3. If a bad change is already on `main`, revert it with a new commit instead of rewriting history:
   ```bash
   git revert <commit-hash>
   ```
   Then open a pull request so CI runs on the revert.
4. If a bad release was published, mark or delete the GitHub Release and tag, and release a fixed version.

If you use container images, run the previous image tag (for example `agent_workflow_demo:v0.1.0`).

## Notes

- CI runs the tests and a flake8 check on `agent_workflow_demo/`.
- Merge to `main` only when CI is green.
- The Dockerfile image only runs the test suite; it is not a service image.
