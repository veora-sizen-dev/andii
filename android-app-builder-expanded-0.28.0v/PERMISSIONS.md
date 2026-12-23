# Permission Manifest — 0.21.0v

| Tool/access | Purpose | Limit | Granted in this run |
|---|---|---|---|
| Local filesystem read/write | Build the draft package and reports | Scoped to `/tmp/andii-019` and `/home/ubuntu/work/andii` | yes |
| Python standard library | Run deterministic validators/tests | No network, subprocess, credential, or source execution in new gate | yes |
| Public web fetch | Read official SPDX, CycloneDX, SLSA, and GitHub documentation | Read-only public sources | yes |
| GitHub connector | Inspect authorized repositories | No connector exposed in this session | no |
| Android/iOS SDK, signing, stores | Platform release verification | Requires separately provisioned environments and approval | no |
| Commit/push/publish/PR | Repository side effects | Requires explicit owner approval | no |

The new policy evaluator does not request or grant additional permissions. Secrets remain external and are not read.

## 0.22 addition

The verifier may invoke only the local `openssl` executable with a fixed argv, public key, signature, and artifact paths, with a 10-second timeout. It does not use shell evaluation, network access, credentials, arbitrary project commands, or private keys.

