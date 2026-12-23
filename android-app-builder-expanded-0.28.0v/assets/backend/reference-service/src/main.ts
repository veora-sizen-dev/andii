import 'reflect-metadata';
import { Logger } from '@nestjs/common';
import { createApp } from './app.js';
import { APP_CONFIG } from './config.js';

const app = await createApp();
const config = app.get(APP_CONFIG);
await app.listen(config.port);
Logger.log(`SaaS reference service listening on http://localhost:${config.port}`, 'Bootstrap');
Logger.log(`OpenAPI: http://localhost:${config.port}/v1/openapi.json`, 'Bootstrap');
