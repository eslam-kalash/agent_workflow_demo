# Deployment Guide

## Running the CI Pipeline

The CI pipeline is automatically triggered on:
- Push to `main` branch
- Pull request to `main` branch

To manually trigger the pipeline, you can push changes to the repository or create a pull request.

## Releasing the Application

1. Create a new release tag (e.g., `v1.0.0`) on GitHub
2. The CI pipeline will automatically run tests and build artifacts
3. If tests pass, the release will be created with the appropriate version

## Deploying to Production

### Manual Deployment

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd agent_workflow_demo
   ```

2. Install dependencies:
   ```bash
   pip install -e .
   ```

3. Run tests to verify functionality:
   ```bash
   pytest tests/
   ```

### Automated Deployment (if configured)

If you have CI/CD configured, deployment can be automated through GitHub Actions or other CI tools.

## Rolling Back Changes

To roll back to a previous version:

1. Identify the commit hash of the previous stable version
2. Checkout that commit:
   ```bash
   git checkout <commit-hash>
   ```

3. Re-deploy the application with this version

Alternatively, if using a deployment system like Kubernetes or Docker:

1. Rollback to the previous container image tag
2. Restart the deployment

## Notes

- The CI pipeline includes code quality checks using flake8
- All tests must pass before any release is created
- The application can be run in a container using the provided Dockerfile
- For production environments, ensure proper environment variables are set
