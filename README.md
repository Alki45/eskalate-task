# eskalate-task
# AI Experts Assignment (Python)

This assignment evaluates your ability to:

- set up a small Python project to run reliably (locally + in Docker),
- pin dependencies for reproducible installs,
- write focused tests to reproduce a bug,
- implement a minimal, reviewable fix.

## What you will do

### 1) Dockerfile (required)

Create a `Dockerfile` so the project can run the test suite in a non-interactive, CI-style environment.

Requirements:

- requirements.txt exists and is used during build (pip install -r requirements.txt)
- pytest must be included/pinned in requirements.txt
- The image must run tests by default (use: `CMD ["python", "-m", "pytest", "-v"]`).
- The build must install dependencies from `requirements.txt`.

### 2) requirements.txt (required)

Create a `requirements.txt` with pinned versions, using this format:

- `package==x.y.z`

### 3) README updates (required)

## How to run tests

### Locally
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run tests:
   ```bash
   pytest -v
   ```

### With Docker
1. Build the image:
   ```bash
   docker build -t assignment-tests .
   ```
2. Run the tests:
   ```bash
   docker run assignment-tests
   ```

## EXPLANATION.md

See [EXPLANATION.md](EXPLANATION.md) for details on the bug and fix.

## Submission

- Submit a public GitHub repository URL containing your solution to the Google form link provided.
