import { Injectable, NestMiddleware } from '@nestjs/common';
import type { NextFunction, Request, Response } from 'express';
import { randomUUID } from 'node:crypto';

const SAFE_REQUEST_ID = /^[A-Za-z0-9._:-]{8,128}$/;

@Injectable()
export class RequestIdMiddleware implements NestMiddleware {
  use(request: Request, response: Response, next: NextFunction): void {
    const incoming = request.header('x-request-id');
    const traceId = incoming && SAFE_REQUEST_ID.test(incoming) ? incoming : randomUUID();
    (request as Request & { traceId?: string }).traceId = traceId;
    response.setHeader('x-request-id', traceId);
    next();
  }
}
