# GitHub Actions Visual Bootcamp Course

A practical 2-day GitHub Actions course built for efficient self-study or live teaching. The course combines a visual PDF, hands-on Node.js labs, starter workflows, broken workflow drills, and solution files so you can learn GitHub Actions by reading, predicting, building, and debugging.

## What Is Included

- **Visual course PDF:** `output/pdf/github-actions-visual-bootcamp.pdf`
- **Hands-on lab project:** `labs/github-actions-node-bootcamp/`
- **Starter workflows:** incomplete GitHub Actions exercises with `TODO` prompts
- **Solution workflows:** completed versions for self-checking
- **Broken workflow drills:** realistic workflow mistakes to diagnose and fix
- **Answer key:** explanations for each lab and debugging drill
- **PDF generator:** `scripts/generate_course_pdf.py`

## Course Overview

The course is organized as a 2-day bootcamp.

### Day 1 - Foundations

You will learn the core mental model of GitHub Actions:

- Repository, workflow, event, job, runner, step, action, and artifact
- First CI workflow with `push` and `pull_request`
- Workflow syntax, expressions, contexts, and manual triggers
- Jobs, steps, outputs, artifacts, and dependencies
- Marketplace actions and local composite actions

### Day 2 - Production Patterns

You will learn the patterns used in real CI/CD pipelines:

- Secrets, variables, and protected environments
- Matrix builds and dependency caching
- Artifact upload/download between jobs
- Reusable workflows with `workflow_call`
- Docker build workflows
- Terraform-style infrastructure workflows
- Security best practices, OIDC, permissions, and injection prevention
- Debugging failed workflows

### Capstone

The final exercise asks you to build a production-style pipeline with:

- Lint and test quality gates
- Docker build phase
- Build summary artifact
- Staging deployment
- Production deployment protected by an environment approval gate

## How The Course Works

Use this loop for each module:

1. Read the matching section in the PDF.
2. Study the diagram and YAML example.
3. Answer the reinforcement questions before looking at the answer key.
4. Open the matching starter workflow in `labs/github-actions-node-bootcamp/.github/workflows/`.
5. Fill in the `TODO` sections.
6. Compare your version with `labs/github-actions-node-bootcamp/solutions/.github/workflows/`.
7. Fix one broken workflow from `labs/github-actions-node-bootcamp/broken-workflows/`.

The point is not to memorize every YAML key. The point is to practice reading a workflow from top to bottom: trigger, permissions, jobs, runner, steps, data movement, and failure behavior.

## Setup

### Prerequisites

Install these locally:

- Git
- Node.js 20 or newer
- npm

Optional, only if you want to regenerate the PDF:

- Python 3
- ReportLab
- Poppler, for rendering PDF pages during visual checks

### Clone The Repository

```bash
git clone https://github.com/boris-aws/github-actions-course.git
cd github-actions-course
```

### Run The Lab App Locally

```bash
cd labs/github-actions-node-bootcamp
npm ci
npm test
npm run lint
node src/app.js
```

Expected result:

- Tests pass
- Lint command completes without syntax errors
- `node src/app.js` prints a greeting

## Lab File Map

```text
labs/github-actions-node-bootcamp/
  .github/workflows/          Starter workflow exercises
  .github/actions/            Local composite action example
  broken-workflows/           Debugging drills
  solutions/.github/workflows/ Completed workflow solutions
  solutions/ANSWER_KEY.md     Lab explanations and fixes
  src/                        Tiny Node.js app
  test/                       Node.js tests
```

## Recommended Lab Order

1. `01-ci.yml` - first CI workflow
2. `02-matrix-cache.yml` - matrix builds and npm cache
3. `03-outputs-artifacts.yml` - passing values and files between jobs
4. `04-docker-build.yml` - Docker build and GHCR push pattern
5. `05-deployment-gates.yml` - protected environments
6. `06-reusable-node-ci.yml` and `06-reusable-caller.yml` - reusable workflows
7. `07-capstone.yml` - full production-style pipeline

## Regenerate The PDF

The generated PDF is already committed. To rebuild it after editing the generator:

```bash
python3 scripts/generate_course_pdf.py
```

The output will be written to:

```text
output/pdf/github-actions-visual-bootcamp.pdf
```

For visual quality checks, render the PDF pages with Poppler:

```bash
mkdir -p tmp/pdfs
pdftoppm -png -r 120 output/pdf/github-actions-visual-bootcamp.pdf tmp/pdfs/github-actions-visual-bootcamp
```

Then inspect the generated PNG pages for spacing, readability, and diagram clarity.

## Learning Goals

By the end of the course, you should be able to:

- Explain how a GitHub event becomes a workflow run
- Write a CI workflow from scratch
- Use `needs`, outputs, artifacts, caches, and matrices correctly
- Protect deployments with environments
- Use reusable workflows to avoid copy-paste pipelines
- Apply least-privilege permissions and safer secret handling
- Debug common workflow failures from logs and YAML structure

## License

This repository uses the license included in `LICENSE`.
