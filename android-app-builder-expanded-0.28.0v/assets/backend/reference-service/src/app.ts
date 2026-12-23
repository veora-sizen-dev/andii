import { INestApplication, Type, VersioningType } from '@nestjs/common';
import { NestFactory } from '@nestjs/core';
import { DocumentBuilder, SwaggerModule } from '@nestjs/swagger';
import type { NextFunction, Request, Response } from 'express';
import { AppModule } from './app.module.js';
import { RequestIdMiddleware } from './common/request-id.middleware.js';

export function configureApp(app: INestApplication): void {
  const middleware = new RequestIdMiddleware();
  app.use((request: Request, response: Response, next: NextFunction) => middleware.use(request, response, next));
  app.getHttpAdapter().getInstance().disable?.('x-powered-by');
  app.enableVersioning({ type: VersioningType.URI });
  app.enableShutdownHooks();

  const openapi = new DocumentBuilder()
    .setTitle('SaaS Backend Reference')
    .setDescription('Tenant-safe NestJS reference service for the backend engineering pack.')
    .setVersion('1.0.0')
    .addServer('http://localhost:3000', 'Local')
    .addBearerAuth({ type: 'http', scheme: 'bearer', bearerFormat: 'JWT' }, 'bearer')
    .addApiKey({ type: 'apiKey', in: 'header', name: 'X-Tenant-Id' }, 'tenant')
    .build();
  const document = SwaggerModule.createDocument(app, openapi, { deepScanRoutes: true });
  SwaggerModule.setup('v1/docs', app, document, {
    jsonDocumentUrl: 'v1/openapi.json',
    swaggerOptions: { persistAuthorization: true },
  });
}

export async function createApp(module: Type<unknown> = AppModule): Promise<INestApplication> {
  const app = await NestFactory.create(module, { bufferLogs: true });
  configureApp(app);
  return app;
}
