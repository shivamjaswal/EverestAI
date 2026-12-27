---
applyTo: "infra/**,.github/workflows/**,**/Dockerfile,**/compose*.yml"
---

# Delivery
Use pinned compatible tool versions and reproducible builds. Prefer
minimal non-root images, explicit health probes, resource requests/limits,
separate config/secrets, and scoped CI permissions. Never store cloud keys
in Git. Prefer GitHub OIDC for approved AWS deployment and least privilege.
Use dry runs or local validation; do not deploy to a remote cluster or cloud
without explicit human approval. Include rollback and cleanup steps.
