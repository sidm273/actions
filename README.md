# actions

Centralized reusable actions/workflows.

## Run Python with uv from another repository

[uv_run.yml](.github/workflows/uv_run.yml).

### Demo action

You can copy the following to use this workflow.

```text
name: Demo of reusable workflows.

on:
  workflow_dispatch:

permissions:
  contents: read

jobs:
  caller_script:
    name: Run script from caller repository
    uses: sidm273/actions/.github/workflows/uv_run.yml@<version_tag>
    with:
      # Checkout defaults to the caller repository at its event ref/commit.
      # Configure arguments inside the script or a Python wrapper.
      script_path: "<your_script_path>"
```

### repository settings

The Actions in your repository must allow this workflow and its nested actions.

1. In your repository -> Settings -> Actions -> General -> Actions permissions.
2. Select: `Allow <user>, and select non-<user>, actions and reusable workflows`
3. Select: Allow actions created by GitHub
4. Select: Require actions to be pinned to a full-length commit SHA
5. In Allow or block specified actions and reusable workflows input section add
   the actions used within the nested workflows.

```text
astral-sh/setup-uv@*
```
