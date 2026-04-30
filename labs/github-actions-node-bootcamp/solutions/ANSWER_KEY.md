# Lab Answer Key

## Starter workflows

- `01-ci.yml`: add `actions/setup-node@v4`, `npm ci`, `npm run lint`, and `npm test`.
- `02-matrix-cache.yml`: expand the matrix to Node `20` and `22` on `ubuntu-latest` and `windows-latest`.
- `03-outputs-artifacts.yml`: expose `steps.version.outputs.value` as a job output, download the artifact in the dependent job, and read the value through `needs.build.outputs.app-version`.
- `04-docker-build.yml`: authenticate to GHCR with `secrets.GITHUB_TOKEN`, then use `docker/build-push-action@v5` with SHA and `latest` tags.
- `05-deployment-gates.yml`: set `environment: ${{ inputs.environment }}` so GitHub environment rules can protect production.
- `06-reusable-node-ci.yml`: use the local composite action, then lint and test. The caller should use the reusable workflow at the job level.
- `07-capstone.yml`: connect lint/test quality gates to build, upload a build summary artifact, deploy staging, then require the production environment.

## Broken workflow drills

### 01 - Missing checkout

`actions/setup-node` with `cache: npm` and `npm ci` need repository files. Add `actions/checkout@v4` before setup.

### 02 - Wrong output syntax

`set-output` is deprecated. Write to `$GITHUB_OUTPUT`:

```yaml
- id: version
  run: echo "version=1.2.3" >> "$GITHUB_OUTPUT"
```

### 03 - Overbroad permissions

Do not use `permissions: write-all` for a lint job. Use:

```yaml
permissions:
  contents: read
```

### 04 - Injection risk

Do not place user-controlled expression values directly in shell code. Pass them through an environment variable:

```yaml
- env:
    PR_TITLE: ${{ github.event.pull_request.title }}
  run: echo "PR title is $PR_TITLE"
```

