import { Controller, Get, HttpCode, Post } from '@nestjs/common';
import { ApiBearerAuth, ApiHeader, ApiOperation, ApiResponse, ApiTags } from '@nestjs/swagger';
import { RequirePermission } from '../authz/policy-engine.js';
import { Outbox } from './outbox.js';

@ApiTags('admin')
@ApiBearerAuth('bearer')
@ApiHeader({ name: 'X-Tenant-Id', required: true })
@RequirePermission('outbox:read')
@Controller({ path: 'admin', version: '1' })
export class AdminController {
  constructor(private readonly outbox: Outbox) {}

  @Get('outbox')
  @ApiOperation({ summary: 'Read outbox counters for the current tenant relay' })
  @ApiResponse({ status: 200, description: 'Pending, delivered and dead-lettered counters.' })
  @ApiResponse({ status: 401, description: 'Missing or invalid bearer token (problem+json).' })
  @ApiResponse({ status: 403, description: 'Tenant mismatch or missing permission (problem+json).' })
  @ApiResponse({ status: 429, description: 'Rate limit exhausted (Retry-After is set).' })
  stats() {
    return this.outbox.stats();
  }

  @Post('outbox/relay')
  @HttpCode(202)
  @RequirePermission('outbox:relay')
  @ApiOperation({ summary: 'Drain pending outbox messages; production runs this in a worker' })
  @ApiResponse({ status: 202, description: 'Relay pass accepted.' })
  @ApiResponse({ status: 401, description: 'Missing or invalid bearer token (problem+json).' })
  @ApiResponse({ status: 403, description: 'Tenant mismatch or missing permission (problem+json).' })
  @ApiResponse({ status: 429, description: 'Rate limit exhausted (Retry-After is set).' })
  async relay() {
    return this.outbox.relay();
  }
}
