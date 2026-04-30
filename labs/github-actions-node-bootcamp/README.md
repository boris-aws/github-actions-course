# GitHub Actions Node Bootcamp Labs

This folder is the hands-on companion for `output/pdf/github-actions-visual-bootcamp.pdf`.

## How to use the labs

1. Read the matching course module.
2. Open the starter workflow in `.github/workflows/`.
3. Fill the `TODO` sections.
4. Compare your work with `solutions/.github/workflows/`.
5. Fix the intentionally broken workflows in `broken-workflows/`.

The sample app uses only built-in Node.js modules so the labs stay focused on GitHub Actions.

## Suggested order

1. `01-ci.yml`
2. `02-matrix-cache.yml`
3. `03-outputs-artifacts.yml`
4. `04-docker-build.yml`
5. `05-deployment-gates.yml`
6. `06-reusable-node-ci.yml` and `06-reusable-caller.yml`
7. `07-capstone.yml`

## Local app commands

```bash
npm test
npm run lint
node src/app.js
```

