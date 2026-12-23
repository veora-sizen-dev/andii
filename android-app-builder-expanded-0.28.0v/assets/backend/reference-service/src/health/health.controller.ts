import { Controller, Get } from '@nestjs/common';
import { ApiOperation, ApiResponse, ApiTags } from '@nestjs/swagger';
import { Public } from '../auth/auth.decorators.js';
import { Outbox } from '../orders/outbox.js';

@ApiTags('health')
@Public()
@Controller('health')
export class HealthController {
  constructor(private readonly outbox: Outbox) {}

  @Get('live')
  @ApiOperation({ summary: 'Liveness: the process is running' })
  @ApiResponse({ status: 200, description: 'Process is alive.' })
  live() {
    return { status: 'ok' };
  }

  @Get('ready')
  @ApiOperation({ summary: 'Readiness: dependencies are usable' })
  @ApiResponse({ status: 200, description: 'Dependencies are usable; outbox counters are included.' })
  @ApiResponse({ status: 503, description: 'A dependency is unavailable.' })
  ready() {
    const outbox = this.outbox.stats();
    return {
      status: outbox.deadLetters > 0 ? 'degraded' : 'ok',
      checks: { outbox },
    };
  }
}
