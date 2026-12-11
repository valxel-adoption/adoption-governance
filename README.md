# adoption-governance

Which valxel-adoption repos follow the Valxel platform's repo standards, and the job that keeps them
there. The standards themselves aren't here: they're the platform's (agentic-sdlc
`config/repos.yaml`), so both orgs follow one definition. This org decides which of its repos follow
them, what each one requires, and applies them with its own GitHub App.

- `repos.yaml`: the repos, and the CI checks each requires before a pull request merges.
- `.github/workflows/repo-standards.yml`: checks every day; run it with `apply` to fix drift.
  Pull requests run `config`, which checks every listed repo gets a plan.

To add a repo, list it in `repos.yaml`. To take a newer version of the standards, bump
`AGENTIC_SDLC_REF` in the workflow.

The adoption repos aren't lanes: nothing here adds the pipeline's `valxel/gates` check, so they merge
on their own CI, not through the SDLC's gates.
