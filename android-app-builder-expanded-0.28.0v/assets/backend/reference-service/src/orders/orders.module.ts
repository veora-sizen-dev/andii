import { Module } from '@nestjs/common';
import { APP_CONFIG, type AppConfig } from '../config.js';
import { AdminController } from './admin.controller.js';
import { OrdersController } from './orders.controller.js';
import { OrdersRepository } from './orders.repository.js';
import { OrdersService } from './orders.service.js';
import { Outbox } from './outbox.js';

@Module({
  controllers: [OrdersController, AdminController],
  providers: [
    OrdersRepository,
    OrdersService,
    {
      provide: Outbox,
      useFactory: (config: AppConfig) => new Outbox(config.outboxMaxAttempts),
      inject: [APP_CONFIG],
    },
  ],
  exports: [Outbox],
})
export class OrdersModule {}
