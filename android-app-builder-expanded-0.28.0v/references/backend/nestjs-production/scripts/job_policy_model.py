"""Deterministic policy model only; not BullMQ or PostgreSQL integration code."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Optional


@dataclass
class Job:
    id: str
    tenant: str
    kind: str
    key: str
    digest: str
    status: str
    attempts: int
    max_attempts: int
    available_at: int
    created_at: int
    lease_token: Optional[str] = None
    lease_until: Optional[int] = None
    cancel_requested_at: Optional[int] = None
    completed_at: Optional[int] = None


class JobLedger:
    def __init__(self) -> None:
        self.jobs: dict[str, Job] = {}
        self.by_key: dict[tuple[str, str, str], str] = {}
        self.counter = 0

    def submit(self, tenant: str, kind: str, key: str, digest: str,
               now: int, max_attempts: int = 5) -> Job:
        dedupe = (tenant, kind, key)
        existing_id = self.by_key.get(dedupe)
        if existing_id:
            existing = self.jobs[existing_id]
            if existing.digest != digest:
                raise ValueError('dedupe key reused with different payload')
            return existing
        self.counter += 1
        job = Job(f'job-{self.counter}', tenant, kind, key, digest, 'queued',
                  0, max_attempts, now, now)
        self.jobs[job.id] = job
        self.by_key[dedupe] = job.id
        return job

    def claim(self, job_id: str, worker: str, now: int, lease_seconds: int = 30) -> Optional[str]:
        job = self.jobs[job_id]
        reclaimable = job.status == 'running' and job.lease_until is not None and job.lease_until <= now
        ready = job.status in ('queued', 'retry_wait') and job.available_at <= now
        if job.status == 'cancel_requested' and job.lease_until is not None and job.lease_until <= now:
            job.status = 'cancelled'; job.completed_at = now
            job.lease_token = None; job.lease_until = None
            return None
        if not (ready or reclaimable):
            return None
        if job.attempts >= job.max_attempts:
            job.status = 'dead_letter'; job.completed_at = now
            job.lease_token = None; job.lease_until = None
            return None
        job.attempts += 1
        self.counter += 1
        token = f'fence-{self.counter}-{worker}'
        job.status = 'running'; job.lease_token = token
        job.lease_until = now + lease_seconds
        return token

    def complete(self, job_id: str, token: str, now: int) -> bool:
        job = self.jobs[job_id]
        if job.lease_token != token or job.status not in ('running', 'cancel_requested'):
            return False
        job.status = 'cancelled' if job.cancel_requested_at is not None else 'succeeded'
        job.completed_at = now
        job.lease_token = None; job.lease_until = None
        return True

    def fail(self, job_id: str, token: str, now: int, retryable: bool = True) -> bool:
        job = self.jobs[job_id]
        if job.lease_token != token or job.status != 'running':
            return False
        job.lease_token = None; job.lease_until = None
        if not retryable or job.attempts >= job.max_attempts:
            job.status = 'dead_letter'; job.completed_at = now
        else:
            job.status = 'retry_wait'
            job.available_at = now + min(900, 2 ** job.attempts)
        return True

    def cancel(self, job_id: str, now: int) -> str:
        job = self.jobs[job_id]
        if job.status in ('succeeded', 'failed', 'dead_letter', 'cancelled'):
            return job.status
        job.cancel_requested_at = now
        if job.status in ('queued', 'retry_wait'):
            job.status = 'cancelled'; job.completed_at = now
        else:
            job.status = 'cancel_requested'  # active worker must observe cooperatively
        return job.status

    def purge(self, now: int, success_days: int = 7, failure_days: int = 30) -> int:
        success_cutoff = now - success_days * 86400
        failure_cutoff = now - failure_days * 86400
        remove = []
        for job_id, job in self.jobs.items():
            if job.completed_at is None:
                continue
            cutoff = failure_cutoff if job.status in ('failed', 'dead_letter') else success_cutoff
            if job.completed_at < cutoff:
                remove.append(job_id)
        for job_id in remove:
            job = self.jobs.pop(job_id)
            self.by_key.pop((job.tenant, job.kind, job.key), None)
        return len(remove)
