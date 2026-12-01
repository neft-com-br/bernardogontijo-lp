# OPS-1648

## Objective
Publish bernardogontijo-lp from the Ryzen deploy publisher gated on the Woodpecker master push pipeline instead of GitHub Actions CI.

## Scope
This repository holds only the CI side: `.woodpecker/ci.yaml` (merged in #3 as 749a33bb) runs `npm ci` + `npm run build` on master pushes and pull requests. The publisher gate (`"gate": "woodpecker"` in `scripts/deploy-publisher/services.json`) lives in the ops repo (ops#797, 810fe397). This record update is the first master push after that gate switch.

## Definition of done
The master SHA of this change runs `.woodpecker/ci.yaml` to `success` (Woodpecker repo id 2) and the publisher receipt for that SHA shows `result: published` with `gate: woodpecker#<pipeline>`.

## Decisions and findings
- Single publication path: the repository variable `DEPLOY_PROVIDER_BERNARDOGONTIJO_LP` is `woodpecker` (read via `gh api repos/neft-com-br/bernardogontijo-lp/actions/variables/DEPLOY_PROVIDER_BERNARDOGONTIJO_LP` on 30/11), and the Actions run for 749a33bb (46505797707) shows `build success`, `deploy skipped`. The #2 merge (d5937ec2) only unguarded the `build` job; the `deploy` job condition (`.github/workflows/deploy.yml:50`) is what reads the variable.
- 749a33bb was published under `gate: base-head+ci:1` because services.json still had the Actions gate at that moment; the Woodpecker-gated path is proven only by a later master SHA.
- Repository has no gitlink (Woodpecker clone inits submodules).

## Readers of changed state
none — documentation-only change; the publisher republishes the same site content.

## Implementation and verification
- Woodpecker pipelines: #2 (pull_request 550e80e8) success, #3 (push 749a33bb) success.

## Delivery and next steps
Merge; verify the Woodpecker push pipeline and the `gate: woodpecker#N` receipt for the merge SHA.

## Memory
OPS-1648 memories: agent:20261130171127313852 (Woodpecker worker transport), agent:20261130151823775862 (tunnel).
