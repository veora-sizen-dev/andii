import {
  CallHandler,
  ExecutionContext,
  Injectable,
  Module,
  NestInterceptor,
  SetMetadata,
} from '@nestjs/common';
import { Reflector } from '@nestjs/core';
import type { Response } from 'express';
import { createHash } from 'node:crypto';
import { firstValueFrom, from, map, type Observable } from 'rxjs';
import { ProblemError } from '../common/problem.js';
import { APP_CONFIG, type AppConfig } from '../config.js';
import type { TenantedRequest } from '../tenancy/tenant.guard.js';
import { IdempotencyStore } from './idempotency.store.js';

export const IDEMPOTENT_KEY = 'idempotent';
export const Idempotent = (): MethodDecorator => SetMetadata(IDEMPOTENT_KEY, true);
const KEY_PATTERN = /^[A-Za-z0-9._:-]{8,128}$/;

@Injectable()
export class IdempotencyInterceptor implements NestInterceptor {
  constructor(
    private readonly reflector: Reflector,
    private readonly store: IdempotencyStore,
  ) {}

  intercept(context: ExecutionContext, next: CallHandler): Observable<unknown> {
    const enabled = this.reflector.get<boolean>(IDEMPOTENT_KEY, context.getHandler());
    if (!enabled) return next.handle();

    const http = context.switchToHttp();
    const request = http.getRequest<TenantedRequest>();
    const response = http.getResponse<Response>();
    const principal = request.principal;
    if (!principal || !request.tenantId) throw new Error('Idempotency requires auth and tenancy');

    const key = request.header('idempotency-key')?.trim();
    if (!key || !KEY_PATTERN.test(key)) {
      throw new ProblemError(400, 'idempotency_key_required', 'A valid Idempotency-Key header is required (8-128 chars).');
    }

    const requestHash = createHash('sha256')
      .update(`${request.method}\n${request.path}\n${JSON.stringify(request.body ?? {})}`)
      .digest('hex');
    const scopedKey = `${request.tenantId}:${principal.sub}:${key}`;

    return from(
      this.store.execute(scopedKey, requestHash, async () => {
        const body = await firstValueFrom(next.handle());
        return { status: response.statusCode, body };
      }),
    ).pipe(
      map((result) => {
        if (result.replayed) response.setHeader('Idempotency-Replayed', 'true');
        response.status(result.status);
        return result.body;
      }),
    );
  }
}

@Module({
  providers: [
    {
      provide: IdempotencyStore,
      useFactory: (config: AppConfig) =>
        new IdempotencyStore(config.idempotencyTtlMs, config.idempotencyMaxEntries),
      inject: [APP_CONFIG],
    },
    IdempotencyInterceptor,
  ],
  exports: [IdempotencyStore, IdempotencyInterceptor],
})
export class IdempotencyModule {}
