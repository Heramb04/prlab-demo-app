# prlab-demo-app

Demo application repo for **prlab** — a tiny FastAPI + Postgres app whose
health page displays its own PR number, git SHA, and node type
(spot/on-demand). Opening a pull request here is the golden-path trigger
for the whole [prlab](https://github.com/Heramb04/prlab) preview-environments
platform.

This repo only builds and pushes container images (via GitHub OIDC → ECR,
no stored AWS keys). It never touches the Kubernetes cluster directly —
that's ArgoCD's job, pulling from the platform repo. See
[prlab-infra/docs/architecture.md](https://github.com/Heramb04/prlab/blob/main/docs/architecture.md)
for why.

Status: live. Open a PR here and ArgoCD stands up a full preview
environment automatically — see the platform repo's README for the flow.
<!-- phase 3 acceptance: hardened chart + policies + reaper -->
