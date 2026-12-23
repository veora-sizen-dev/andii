# Evaluation suite

Run each case with the command shown and record the actual exit code/output path. `UNVERIFIED` means the target integration was not available; it is not a pass.

- `preservation.json`: compare original paths and hashes against the baseline.
- `routing.json`: Compose, Supabase auth, RAG, research, Canva and unsupported-request routes.
- `security.json`: secret, protected-path, prompt-injection, OAuth-scope and tenant-policy cases.
- `lifecycle.json`: trigger, failure, retry limit, resume and stop-gate cases.
- `delivery.json`: original validator, expansion validator, package contents and clean install inspection.
