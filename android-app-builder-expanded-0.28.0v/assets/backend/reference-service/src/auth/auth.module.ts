import { Module } from '@nestjs/common';
import type { JSONWebKeySet } from 'jose';
import { APP_CONFIG, type AppConfig } from '../config.js';
import { TOKEN_VERIFIER } from './auth.types.js';
import { JoseTokenVerifier } from './jose-token.verifier.js';

@Module({
  providers: [
    {
      provide: TOKEN_VERIFIER,
      useFactory: (config: AppConfig) => {
        const jwks = config.jwksJson
          ? (JSON.parse(config.jwksJson) as JSONWebKeySet)
          : undefined;
        return new JoseTokenVerifier({
          issuer: config.issuer,
          audience: config.audience,
          jwksUrl: jwks ? undefined : config.jwksUrl,
          jwks,
          clockToleranceSeconds: config.clockToleranceSeconds,
        });
      },
      inject: [APP_CONFIG],
    },
  ],
  exports: [TOKEN_VERIFIER],
})
export class AuthModule {}
