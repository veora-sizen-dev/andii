# 09 · Storage: bytes are not rows

## The object-storage model

Store files in S3-compatible object storage, not in the relational database, unless the files are
small, few and truly transactional with a row. The database holds **metadata** (owner, tenant, size,
content type, checksum, scan status, object key); the object store holds **bytes**. This keeps
backups, replication and CDN delivery sane.

```text
Android ──1. request upload slot──▶ API
        ◀─2. presigned PUT URL──────┘
        ──3. PUT bytes ─────────────▶ Object storage
        ──4. confirm upload─────────▶ API ──▶ metadata row, scan job
```

Direct-to-storage upload avoids proxying large files through the API. The API authorizes the upload,
chooses the object key, sets limits and returns a short-lived presigned URL. The client uploads, then
calls a confirm endpoint; the server verifies the object exists, size/content type/checksum, and
marks it ready. Do not mark a file ready before verification.

## Object keys and tenant isolation

Use opaque, server-generated keys with the tenant and a random ID:

```text
tenants/<tenant_id>/uploads/<uuid>/<sanitized-filename>
```

Rules:

- Never use the client's raw filename as the key; sanitize, length-bound and strip path separators.
- Include the tenant in the key so bucket policies/lifecycle rules can scope by prefix.
- Keep the bucket private; serve via short-lived signed URLs or a CDN with signed cookies.
- Do not rely on unguessable keys as authorization; check metadata/tenant on every access.
- Store the original filename separately for display; do not trust it in `Content-Disposition`
  without encoding.

## Presigned upload contract

```http
POST /v1/files/upload-slots
Authorization: Bearer <token>
X-Tenant-Id: tenant-a
Content-Type: application/json

{
  "filename": "receipt.pdf",
  "contentType": "application/pdf",
  "sizeBytes": 245760,
  "sha256": "9f2c..."
}
```

Response:

```json
{
  "fileId": "fil_01J8...",
  "uploadUrl": "https://storage.example.com/...&X-Amz-Signature=...",
  "method": "PUT",
  "headers": {"Content-Type": "application/pdf"},
  "expiresAt": "2026-12-12T10:10:00Z"
}
```

Server-side checks:

- Allowed content types (magic bytes, not just the header) and maximum size.
- Filename length/extension; reject double extensions and control characters.
- Quota/tenant storage budget; rate-limit upload-slot creation.
- Presigned URL expiry (5–15 minutes), single object, exact content length/type where supported.
- Virus/malware scan job after upload; quarantine until clean.
- Image processing (strip EXIF/GPS, resize, re-encode) before public delivery.

## Download and authorization

- Private objects: issue a short-lived signed GET URL after checking tenant, ownership and role.
- Public assets: CDN with cache headers; never expose a bucket listing.
- Range requests: supported by S3/Appwrite segmented storage; useful for video/large PDFs.
- Content-Disposition: `attachment` for user uploads unless inline rendering is intended.
- `Content-Type` and `X-Content-Type-Options: nosniff`; avoid rendering untrusted HTML/SVG inline.
- Audit downloads of sensitive files; log file ID, actor, tenant, timestamp, not the bytes.

## Encryption

- **In transit:** TLS 1.2+ everywhere, HSTS, no mixed content.
- **At rest:** provider-managed encryption is the baseline; customer-managed keys (KMS) when required.
- **Application-level:** Appwrite encrypts each file with a random key wrapped by a versioned master
  key and supports segmented encryption for large files (`src/Appwrite/Storage/Encryption.php`). This
  protects against bucket-level exposure but adds CPU and key-management complexity. Use it when the
  threat model includes storage operators or shared buckets, not by default for every image.
- **Key rotation:** store the key version with the file metadata; decrypt with the old version, rewrap
  lazily; never delete old keys until all objects are migrated.
- **Client-side encryption:** only when the server must not see plaintext; key recovery and sharing
  become the hard problems.

## Supabase Storage

Supabase Storage is an S3-backed service with Postgres-backed permissions. Objects are accessed
through the Storage API; RLS-like policies on `storage.objects` decide who can read/write a path.
Buckets can be public or private; private buckets use signed URLs.

Practical rules:

- Keep buckets private by default; public buckets are for static brand assets.
- Policies should check `bucket_id`, the tenant path prefix and `auth.uid()`; do not use a policy that
  only checks "authenticated".
- Use the service-role key only in trusted server/edge code; never in Android.
- Set file size limits and allowed MIME types per bucket.
- Use image transformations carefully; they can be CPU-expensive and cache-busting.
- Test policies through the `anon`/`authenticated` roles, including cross-tenant path access.

## Appwrite Storage

Appwrite Storage provides buckets, file permissions, previews/transformations and encryption. Files
are documents with permissions; access can be granted to users, teams, roles or `any`. Use:

- Bucket-level maximum file size and allowed extensions.
- File-level permissions that include the tenant/team; do not use `any` for private uploads.
- Signed URLs with expiry for private delivery.
- Antivirus integration/webhook if the deployment supports it; otherwise scan asynchronously before
  marking ready.

## Quotas, lifecycle and cost

| Control | Why |
|---|---|
| Per-tenant byte/object quota | Prevent one tenant filling the bucket |
| Per-user upload rate limit | Abuse and cost control |
| Lifecycle rules (IA/glacier/delete) | Cost and retention compliance |
| Orphan cleanup | Failed uploads leave objects without metadata |
| Deduplication by SHA-256 (optional) | Storage savings, but beware cross-tenant existence leaks |
| Backup/versioning | Ransomware and accidental deletion |
| Egress/CDN budget | Video and large downloads dominate cost |

## Failure modes

| Symptom | Cause | Fix |
|---|---|---|
| Upload succeeds, file missing in app | Confirm step not called/failed | Idempotent confirm; reconcile job |
| 403 on signed URL | Clock skew, expired URL, wrong region | Short expiry, server time sync, correct endpoint |
| Wrong content type | Client header trusted | Inspect magic bytes server-side |
| Path traversal | Raw filename used as key | Server-generated keys, sanitize |
| Private file public | Bucket policy/public URL | Private bucket + signed GET + test |
| EXIF leaks location | No image re-encode | Strip metadata before publish |
| Huge bill | No quotas/lifecycle | Quotas, lifecycle, compression, CDN |

Next: [10-rate-limits-resilience](10-rate-limits-resilience.md).
