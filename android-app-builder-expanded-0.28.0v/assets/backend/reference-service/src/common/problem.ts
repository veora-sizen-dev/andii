import {
  ArgumentsHost,
  Catch,
  ExceptionFilter,
  HttpException,
  HttpStatus,
  Logger,
} from '@nestjs/common';
import type { Request, Response } from 'express';
import { randomUUID } from 'node:crypto';

export interface ProblemDetails {
  type: string;
  title: string;
  status: number;
  detail: string;
  instance: string;
  code: string;
  traceId: string;
  errors?: Array<{ field: string; message: string }>;
}

export class ProblemError extends Error {
  constructor(
    public readonly status: number,
    public readonly code: string,
    message: string,
    public readonly errors?: Array<{ field: string; message: string }>,
  ) {
    super(message);
  }
}

export function problem(
  status: number,
  code: string,
  detail: string,
  instance: string,
  traceId: string,
  errors?: Array<{ field: string; message: string }>,
): ProblemDetails {
  return {
    type: `https://errors.example.com/${code}`,
    title: titleForStatus(status),
    status,
    detail,
    instance,
    code,
    traceId,
    ...(errors ? { errors } : {}),
  };
}

function titleForStatus(status: number): string {
  const titles: Record<number, string> = {
    400: 'Bad Request',
    401: 'Unauthorized',
    403: 'Forbidden',
    404: 'Not Found',
    409: 'Conflict',
    422: 'Unprocessable Content',
    429: 'Too Many Requests',
    500: 'Internal Server Error',
    503: 'Service Unavailable',
  };
  return titles[status] ?? 'Error';
}

function traceIdOf(request: Request): string {
  return (request as Request & { traceId?: string }).traceId ?? randomUUID();
}

/**
 * One error envelope for every failure. Clients can switch on `code` without
 * parsing English prose, and `traceId` joins the response to the server log.
 */
@Catch()
export class ProblemDetailsFilter implements ExceptionFilter {
  private readonly logger = new Logger(ProblemDetailsFilter.name);

  catch(exception: unknown, host: ArgumentsHost): void {
    const ctx = host.switchToHttp();
    const response = ctx.getResponse<Response>();
    const request = ctx.getRequest<Request>();
    const traceId = traceIdOf(request);

    let status = HttpStatus.INTERNAL_SERVER_ERROR;
    let code = 'internal_error';
    let detail = 'An unexpected error occurred.';
    let errors: Array<{ field: string; message: string }> | undefined;

    if (exception instanceof ProblemError) {
      status = exception.status;
      code = exception.code;
      detail = exception.message;
      errors = exception.errors;
    } else if (exception instanceof HttpException) {
      status = exception.getStatus();
      const payload = exception.getResponse();
      if (typeof payload === 'string') {
        detail = payload;
      } else if (payload && typeof payload === 'object') {
        const record = payload as Record<string, unknown>;
        detail = String(record.message ?? exception.message);
        code = String(record.code ?? codeForStatus(status));
        if (Array.isArray(record.errors)) {
          errors = record.errors as Array<{ field: string; message: string }>;
        }
      }
      if (code === 'internal_error') code = codeForStatus(status);
    } else {
      this.logger.error({ traceId, exception }, 'Unhandled exception');
    }

    const body = problem(status, code, detail, request.originalUrl, traceId, errors);
    response.status(status).type('application/problem+json').send(body);
  }
}

export function codeForStatus(status: number): string {
  switch (status) {
    case 400:
      return 'bad_request';
    case 401:
      return 'unauthorized';
    case 403:
      return 'forbidden';
    case 404:
      return 'not_found';
    case 409:
      return 'conflict';
    case 429:
      return 'rate_limited';
    default:
      return status >= 500 ? 'internal_error' : 'request_failed';
  }
}
