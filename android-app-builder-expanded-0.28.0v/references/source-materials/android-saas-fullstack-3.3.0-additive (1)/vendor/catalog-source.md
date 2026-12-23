# Full-Stack Android AI SaaS Application — Agent Skills Catalog

**نوع الملف:** دليل روابط مباشرة لملفات `SKILL.md`  
**تاريخ الجمع:** 10 ديسمبر 2026  
**النطاق:** Android Native + Backend/API + Web Frontend/Admin + Databases + Cloud/Hosting/DevOps + Payments + Cybersecurity + AI Agents/MCP + SaaS/Identity.

---

## 0. كيفية استخدام هذا الكتالوج

هذا الملف مرجع اكتشاف أولي لمهارات الوكلاء. كل رابط أدناه يشير إلى ملف مهارة داخل مستودع GitHub، وليس إلى صفحة المستودع الرئيسية. جرى اكتشاف المسارات عبر أشجار GitHub للمستودعات والـ branches المشار إليها في الروابط؛ وهذا يثبت وجود المسار عند وقت الجمع، لكنه **لا يُعدّ تدقيقًا كاملًا لمحتوى كل ملف أو ترخيصه أو أمانه**.

### قواعد الانتقاء

1. فضّل مهارات الجهة المالكة للتقنية أو المستودعات الرسمية قبل نسخ المجتمع.
2. اقرأ `SKILL.md` كاملًا قبل تثبيته، وتحقق من `name`, `description`, `allowed-tools`, والمراجع والسكربتات الخارجية.
3. افحص أوامر shell، تنزيل الملفات، طلبات الشبكة، الوصول إلى البيئة، والتعامل مع الأسرار قبل تنفيذ أي تعليمات.
4. لا تثبّت عدة مهارات متعارضة للوظيفة نفسها. اختر مهارة رئيسية واحدة، ثم أضف مهارات تخصصية تكملها.
5. بعض الروابط متشابهة أو نسخ/مرايا للمهارة ذاتها داخل حزم متعددة (مثل مهارات Codex/Claude/Perplexity). عدد الروابط لا يساوي عدد القدرات المستقلة.
6. افحص التوافق مع بيئة الوكيل المستخدمة (Claude Code, Codex, Cursor, Gemini CLI, Antigravity وغيرها)؛ لا تفترض أن جميع المهارات متوافقة تلقائيًا.

### المستودعات الأساسية التي استُخدمت في الاستكشاف

- https://github.com/TerminalSkills/skills
- https://github.com/sickn33/agentic-awesome-skills
- https://github.com/openai/plugins
- https://github.com/microsoft/skills
- https://github.com/autohandai/community-skills
- https://github.com/OneWave-AI/claude-skills
- https://github.com/d-padmanabhan/agent-engineering-handbook
- https://github.com/mulosbron/db-architecture-skills
- https://github.com/nestjs/agent-skills
- https://github.com/anthropics/skills
- https://github.com/vercel-labs/agent-skills
- https://github.com/supabase/agent-skills
- https://github.com/cloudflare/skills
- https://github.com/better-auth/skills

---

# 1. Back-end Components & Technologies Layers

**الطبقات الفرعية:** Backend architecture, API design, REST/GraphQL/gRPC, server frameworks, business logic, queues/workers, integration, validation, contract testing.

### 1.1 Server runtimes and backend frameworks

- https://github.com/TerminalSkills/skills/blob/main/skills/actix-web/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/adonisjs/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/axum/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/django/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/express/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/fastapi/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/fastify/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/flask/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/gin/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/hapi/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/hono/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/koa/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/laravel/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/nestjs/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/node/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/phoenix/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/rails/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/spring-boot/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/strapi/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/golang/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/rust/SKILL.md

### 1.2 API contracts, protocols and service integration

- https://github.com/TerminalSkills/skills/blob/main/skills/graphql/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/graphql-yoga/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/grpc/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/hono-rpc/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/openapi-spec/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/rest-api/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/websocket-builder/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-api-platform-builder/skills/api-contract-testing/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-api-platform-builder/skills/api-design-principles/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-api-platform-builder/skills/api-documentation/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-api-platform-builder/skills/api-endpoint-builder/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-api-platform-builder/skills/api-patterns/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-api-platform-builder/skills/api-rate-limit-handler/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-api-platform-builder/skills/api-security-best-practices/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-api-platform-builder/skills/openapi-spec-generation/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-automation-builder/skills/api-integration/SKILL.md

### 1.3 Python services, domain architecture and backend engineering

- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-python-api-builder/skills/async-python-patterns/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-python-api-builder/skills/django-pro/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-python-api-builder/skills/fastapi-pro/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-python-api-builder/skills/fastapi-templates/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-python-api-builder/skills/pydantic-models-py/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-python-api-builder/skills/python-patterns/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-python-api-builder/skills/python-pro/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-python-api-builder/skills/python-testing-patterns/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-architecture-design/skills/architecture-patterns/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-architecture-design/skills/cqrs-implementation/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-architecture-design/skills/ddd-context-mapping/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-architecture-design/skills/ddd-strategic-design/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-architecture-design/skills/ddd-tactical-patterns/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-architecture-design/skills/domain-driven-design/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-architecture-design/skills/event-sourcing-architect/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-architecture-design/skills/microservices-patterns/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-architecture-design/skills/saga-orchestration/SKILL.md
- https://github.com/nestjs/agent-skills/blob/master/plugins/nestjs/skills/nestjs-auth/SKILL.md
- https://github.com/nestjs/agent-skills/blob/master/plugins/nestjs/skills/nestjs-data/SKILL.md
- https://github.com/nestjs/agent-skills/blob/master/plugins/nestjs/skills/nestjs-feature/SKILL.md
- https://github.com/nestjs/agent-skills/blob/master/plugins/nestjs/skills/nestjs-production/SKILL.md
- https://github.com/nestjs/agent-skills/blob/master/plugins/nestjs/skills/nestjs-testing/SKILL.md
- https://github.com/nestjs/agent-skills/blob/master/plugins/nestjs/skills/nestjs/SKILL.md

---

# 2. Front-end Components & Technologies Layers

**الطبقات الفرعية:** Native mobile UI, web UI, React/Next.js, design systems, forms, accessibility, client-side state/data fetching, component testing.

### 2.1 Native and cross-platform mobile UI

- https://github.com/TerminalSkills/skills/blob/main/skills/expo/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/flutter/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/kotlin-multiplatform/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/react-native/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/react-native-reanimated/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/swiftui-liquid-glass/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/swiftui-performance-audit/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/swiftui-ui-patterns/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/swiftui-view-refactor/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-mobile-app-builder/skills/flutter-expert/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-mobile-app-builder/skills/mobile-developer/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-mobile-app-builder/skills/react-native-architecture/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-mobile-app-builder/skills/multi-platform-apps-multi-platform/SKILL.md

### 2.2 Web frameworks, component systems and design systems

- https://github.com/TerminalSkills/skills/blob/main/skills/angular/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/nextjs/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/preact/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/react/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/shadcn-ui/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/svelte/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/sveltekit/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/vue/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/material-ui/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/radix-ui/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/aceternity-ui/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/ag-ui/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/3x-ui/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/frontend-design/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/ui-ux-pro-max/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-web-app/skills/frontend-design/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-web-app/skills/frontend-developer/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-web-app/skills/nextjs-app-router-patterns/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-web-app/skills/nextjs-best-practices/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-web-app/skills/react-best-practices/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-web-app/skills/react-patterns/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-web-app/skills/shadcn/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-web-app/skills/tailwind-patterns/SKILL.md

### 2.3 Forms, accessibility, browser and component testing

- https://github.com/TerminalSkills/skills/blob/main/skills/accessibility-auditor/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/form-cro/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/formbricks/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/formik/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/playwright-mcp/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/playwright-testing/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/react-aria/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/react-hook-form/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/storybook/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/vitest/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-accessibility-inclusive-ux/skills/accesslint-audit/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-accessibility-inclusive-ux/skills/accesslint-diff/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-accessibility-inclusive-ux/skills/accesslint-scan/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-accessibility-inclusive-ux/skills/fixing-accessibility/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-accessibility-inclusive-ux/skills/playwright-skill/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-accessibility-inclusive-ux/skills/screen-reader-testing/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-accessibility-inclusive-ux/skills/ui-a11y/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-accessibility-inclusive-ux/skills/ui-states/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-accessibility-inclusive-ux/skills/wcag-audit-patterns/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-accessibility-inclusive-ux/skills/webapp-testing/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-design-studio/skills/frontend-design/SKILL.md
- https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md
- https://github.com/vercel-labs/agent-skills/blob/main/skills/react-best-practices/SKILL.md
- https://github.com/vercel-labs/agent-skills/blob/main/skills/composition-patterns/SKILL.md

---

# 3. Database Components & Technologies Layers

**الطبقات الفرعية:** Relational/NoSQL stores, schema design, ORM/query layers, migrations, caching, analytics/warehousing, backups and vector retrieval.

### 3.1 Relational and NoSQL database engines

- https://github.com/TerminalSkills/skills/blob/main/skills/cassandra/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/clickhouse/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/d1-database/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/influxdb/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/mongodb/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/mysql/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/neo4j/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/neon/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/planetscale/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/postgresql/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/redis/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/sqlite/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/supabase/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/turso/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/realtime-database/SKILL.md

### 3.2 ORM, schema, migrations and query performance

- https://github.com/TerminalSkills/skills/blob/main/skills/database-schema-designer/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/data-migration/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/db-backup/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/drizzle-orm/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/drizzle-studio/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/mongoose/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/postgres-js/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/prisma/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/redis-om/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/schema-versioning/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/schemathesis/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/sql-js/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/sql-optimizer/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/sqlalchemy/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/turso-drizzle/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-api-platform-builder/skills/database-design/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-data-analytics/skills/database-architect/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-data-analytics/skills/postgres-best-practices/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-data-analytics/skills/sql-optimization-patterns/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-data-analytics/skills/sql-pro/SKILL.md

### 3.3 Data engineering, vector and analytics stores

- https://github.com/TerminalSkills/skills/blob/main/skills/airflow/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/dbt/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/elasticsearch-search/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/electric-sql/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/schema-markup/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/sqlmap/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-data-analytics/skills/data-quality-frameworks/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-data-analytics/skills/dbt-transformation-patterns/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-data-engineering-platform/skills/airflow-dag-patterns/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-data-engineering-platform/skills/data-engineer/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-data-engineering-platform/skills/data-quality-frameworks/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-data-engineering-platform/skills/embedding-strategies/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-data-engineering-platform/skills/rag-engineer/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-data-engineering-platform/skills/vector-database-engineer/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-data-engineering-platform/skills/warehouse/SKILL.md
- https://github.com/mulosbron/db-architecture-skills/blob/main/skills/database-admin/SKILL.md
- https://github.com/mulosbron/db-architecture-skills/blob/main/skills/database-architect/SKILL.md
- https://github.com/mulosbron/db-architecture-skills/blob/main/skills/database-design/SKILL.md
- https://github.com/mulosbron/db-architecture-skills/blob/main/skills/database-migration/SKILL.md
- https://github.com/mulosbron/db-architecture-skills/blob/main/skills/drizzle-orm-expert/SKILL.md
- https://github.com/mulosbron/db-architecture-skills/blob/main/skills/nosql-expert/SKILL.md
- https://github.com/mulosbron/db-architecture-skills/blob/main/skills/postgres-best-practices/SKILL.md
- https://github.com/mulosbron/db-architecture-skills/blob/main/skills/postgresql/SKILL.md
- https://github.com/mulosbron/db-architecture-skills/blob/main/skills/prisma-expert/SKILL.md
- https://github.com/mulosbron/db-architecture-skills/blob/main/skills/using-neon/SKILL.md

---

# 4. Hosting, Cloud Infrastructure & DevOps Components

**الطبقات الفرعية:** Cloud providers, compute, storage, containers, orchestration, CI/CD, infrastructure-as-code, edge/serverless, observability and cost controls.

### 4.1 AWS, Azure, Google Cloud and Cloudflare

- https://github.com/TerminalSkills/skills/blob/main/skills/aws-bedrock/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/aws-cli/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/aws-cloudfront/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/aws-ec2/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/aws-ecs/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/aws-lambda/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/aws-rds/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/aws-ses/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/aws-sns/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/aws-sqs/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/azure-blob-storage/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/azure-cli/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/azure-functions/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/gcp-cloud-functions/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/gcp-cloud-run/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/gcp-cloud-storage/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/gcp-gke/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/gcp-networking-observability/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/cloudflare-workers/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/cloudflare/SKILL.md

### 4.2 Containers, infrastructure-as-code and delivery pipelines

- https://github.com/TerminalSkills/skills/blob/main/skills/ansible/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/argocd/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/cicd-pipeline/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/devcontainers/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/docker-helper/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/github-actions/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/jenkins-pipelines/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/kubernetes-helm/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/terraform-iac/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/nginx/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-devops-cloud/skills/aws-serverless/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-devops-cloud/skills/azd-deployment/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-devops-cloud/skills/azure-functions/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-devops-cloud/skills/ci-cd-and-automation/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-devops-cloud/skills/deployment-procedures/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-devops-cloud/skills/devops-troubleshooter/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-devops-cloud/skills/docker-expert/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-devops-cloud/skills/github-actions-templates/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-devops-cloud/skills/kubernetes-architect/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-devops-cloud/skills/terraform-specialist/SKILL.md

### 4.3 Hosting providers, observability and cloud operations

- https://github.com/TerminalSkills/skills/blob/main/skills/cloud-resource-analyzer/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/cloudinary/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/datadog/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/gcloud/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/gcp-alloydb/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/gcp-bigquery/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/gcp-cloud-sql/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/gcp-firestore/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/gcp-waf-cost-optimization/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/gcp-waf-reliability/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/gcp-waf-security/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/grafana/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/k8s-cost-optimizer/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/observability-setup/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/prometheus/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/prometheus-alertmanager/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-api-platform-builder/skills/observability-engineer/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-observability-ir/skills/observability-and-instrumentation/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-observability-ir/skills/observability-engineer/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-observability-ir/skills/performance-engineer/SKILL.md

---

# 5. Payment Systems, Billing & Commerce Components

**الطبقات الفرعية:** Payment provider integration, checkout, subscription lifecycle, billing/invoices, payment webhooks, merchant commerce integration and pricing.

### 5.1 Payment gateways and provider integrations

- https://github.com/TerminalSkills/skills/blob/main/skills/paddle/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/stripe-billing/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/stripe-connect/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/stripe-testing/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-commerce-payments/skills/paypal-integration/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-commerce-payments/skills/stripe-integration/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-api-platform-builder/skills/stripe-integration/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-automation-builder/skills/stripe-automation/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/paypal-integration/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/stripe-integration/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/payment-integration/SKILL.md
- https://github.com/openai/plugins/blob/main/plugins/stripe/skills/stripe-best-practices/SKILL.md
- https://github.com/openai/plugins/blob/main/plugins/stripe/skills/stripe-apps/SKILL.md
- https://github.com/openai/plugins/blob/main/plugins/stripe/skills/stripe-docs/SKILL.md
- https://github.com/openai/plugins/blob/main/plugins/stripe/skills/stripe-projects/SKILL.md
- https://github.com/openai/plugins/blob/main/plugins/stripe/skills/upgrade-stripe/SKILL.md
- https://github.com/openai/plugins/blob/main/plugins/stripe/skills/connect-recommend/SKILL.md
- https://github.com/openai/plugins/blob/main/plugins/vercel/skills/payments/SKILL.md

### 5.2 Subscriptions, billing, checkout, invoicing and monetization

- https://github.com/TerminalSkills/skills/blob/main/skills/billing-automation/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/lemon-squeezy/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/pricing-strategy/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/webhook-processor/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/webhook-security/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-saas-launch-revenue/skills/monetization/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-saas-launch-revenue/skills/pricing-strategy/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/billing-automation/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/invoices-billing/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/monetization/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/payment-accounting/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/payments-received/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/pricing-strategy/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/stripe-supabase-billing-guard/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/tax-register/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/payment-accounting/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills/skills/billing-automation/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills/skills/invoices-billing/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills/skills/monetization/SKILL.md

### 5.3 Commerce platforms, store systems and webhooks

- https://github.com/TerminalSkills/skills/blob/main/skills/bigcommerce/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/shopify/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/woocommerce/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-automation-builder/skills/shopify-automation/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/shopify-apps/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/shopify-automation/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/shopify-development/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/shopify-firebase-app/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/shopify-review-triage/SKILL.md
- https://github.com/openai/plugins/blob/main/plugins/shopify/skills/shopify-admin/SKILL.md
- https://github.com/openai/plugins/blob/main/plugins/shopify/skills/shopify-app-store-review/SKILL.md
- https://github.com/openai/plugins/blob/main/plugins/shopify/skills/shopify-custom-data/SKILL.md
- https://github.com/openai/plugins/blob/main/plugins/shopify/skills/shopify-customer/SKILL.md
- https://github.com/openai/plugins/blob/main/plugins/shopify/skills/shopify-dev/SKILL.md
- https://github.com/openai/plugins/blob/main/plugins/shopify/skills/shopify-functions/SKILL.md
- https://github.com/openai/plugins/blob/main/plugins/shopify/skills/shopify-hydrogen/SKILL.md
- https://github.com/openai/plugins/blob/main/plugins/shopify/skills/shopify-liquid/SKILL.md
- https://github.com/openai/plugins/blob/main/plugins/shopify/skills/shopify-payments-apps/SKILL.md
- https://github.com/openai/plugins/blob/main/plugins/shopify/skills/shopify-polaris-checkout-extensions/SKILL.md
- https://github.com/openai/plugins/blob/main/plugins/twilio-developer-kit/skills/twilio-messaging-webhooks/SKILL.md

---

# 6. Cybersecurity, Identity Security & Compliance Components

**الطبقات الفرعية:** Secure coding, API/database security, secrets, authN/authZ, identity, threat modeling, SAST/DAST, privacy and compliance. هذه المجموعة موجهة للدفاع وتأمين التطبيق؛ لا تتضمن روابط مهارات هجومية أو استغلالية.

### 6.1 Secure application development and code review

- https://github.com/TerminalSkills/skills/blob/main/skills/security-audit/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/owasp-zap/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/xss-detection/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-secure-app-builder/skills/api-security-best-practices/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-secure-app-builder/skills/backend-security-coder/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-secure-app-builder/skills/cc-skill-security-review/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-secure-app-builder/skills/frontend-security-coder/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-secure-app-builder/skills/sast-configuration/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-secure-app-builder/skills/security-requirement-extraction/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-security-engineer/skills/api-security-testing/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-security-engineer/skills/sast-configuration/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-security-engineer/skills/security-auditor/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-security-engineer/skills/threat-modeling-expert/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-security-engineer/skills/vulnerability-scanner/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/api-security-best-practices/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/api-security-testing/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/api-security/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/code-audit/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/container-security-hardening/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/database-security/SKILL.md

### 6.2 Authentication, authorization and identity management

- https://github.com/TerminalSkills/skills/blob/main/skills/auth-system-setup/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/authjs/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/better-auth/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/clerk-auth/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/gcp-auth/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/lucia-auth/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/oauth2-oidc/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-api-platform-builder/skills/auth-implementation-patterns/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-secure-app-builder/skills/auth-implementation-patterns/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/auth-implementation-patterns/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/clerk-auth/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/identity-access-management/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/identity-federation/SKILL.md
- https://github.com/autohandai/community-skills/blob/main/authentication-setup/SKILL.md
- https://github.com/d-padmanabhan/agent-engineering-handbook/blob/main/skills/aws-auth/SKILL.md
- https://github.com/d-padmanabhan/agent-engineering-handbook/blob/main/skills/aws-iam/SKILL.md
- https://github.com/d-padmanabhan/agent-engineering-handbook/blob/main/skills/iam-security-advisor/SKILL.md
- https://github.com/d-padmanabhan/agent-engineering-handbook/blob/main/skills/mcp-resource-server-oauth/SKILL.md
- https://github.com/d-padmanabhan/agent-engineering-handbook/blob/main/skills/okta/SKILL.md
- https://github.com/auth0/agent-skills/blob/main/plugins/auth0/skills/auth0/SKILL.md

### 6.3 Secrets, privacy, audit and compliance controls

- https://github.com/TerminalSkills/skills/blob/main/skills/audit-logging/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/gdpr-compliance/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/pci-dss-compliance/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-devops-cloud/skills/incident-responder/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-devops-cloud/skills/secrets-management/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-observability-ir/skills/incident-responder/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-privacy-compliance-engineering/skills/gdpr-data-handling/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-privacy-compliance-engineering/skills/pci-compliance/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-privacy-compliance-engineering/skills/privacy-by-design/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-secure-app-builder/skills/dependency-management-deps-audit/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-privacy-compliance-engineering/skills/cc-skill-security-review/SKILL.md
- https://github.com/d-padmanabhan/agent-engineering-handbook/blob/main/skills/codebase-security-audit/SKILL.md
- https://github.com/d-padmanabhan/agent-engineering-handbook/blob/main/skills/security-testing/SKILL.md
- https://github.com/d-padmanabhan/agent-engineering-handbook/blob/main/skills/aws-security/SKILL.md
- https://github.com/d-padmanabhan/agent-engineering-handbook/blob/main/skills/zero-trust/SKILL.md

---

# 7. AI Agents, LLMs, MCP Servers & API Connectors

**الطبقات الفرعية:** Agent frameworks, MCP client/server, tool calling, retrieval/RAG, embeddings, model providers, evaluation, memory, guardrails and orchestration.

### 7.1 Agent frameworks and orchestration

- https://github.com/TerminalSkills/skills/blob/main/skills/a2a-protocol/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/agent-memory/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/agent-sandbox/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/agent-swarm-orchestration/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/agent-workflow-packager/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/agentscope/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/crewai/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/langchain/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/langgraph/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/llamaindex/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/microsoft-agent-framework/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/openai-agents/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/pydantic-ai/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/squad-agents/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-agent-mcp-builder/skills/ai-agents-architect/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-agent-mcp-builder/skills/agent-memory-systems/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-agent-mcp-builder/skills/langgraph/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-agent-mcp-builder/skills/agent-evaluation/SKILL.md

### 7.2 MCP clients, servers and tool integrations

- https://github.com/TerminalSkills/skills/blob/main/skills/mcp-client/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/mcp-server-builder/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/stitch-mcp/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/playwright-mcp/SKILL.md
- https://github.com/anthropics/skills/blob/main/skills/mcp-builder/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-agent-mcp-builder/skills/mcp-builder/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-agent-mcp-builder/skills/mcp-tool-developer/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-automation-builder/skills/mcp-builder/SKILL.md
- https://github.com/VeerMuchandi/rad-skills/blob/4d1c516876206b112844758b65d4f042ed0b69f7/api_to_mcp_wrapper/SKILL.md
- https://github.com/d-padmanabhan/agent-engineering-handbook/blob/main/skills/mcp-development/SKILL.md
- https://github.com/d-padmanabhan/agent-engineering-handbook/blob/main/skills/mcp-resource-server-oauth/SKILL.md
- https://github.com/d-padmanabhan/agent-engineering-handbook/blob/main/skills/agents-sdk/SKILL.md

### 7.3 Model providers, LLM application patterns and prompting

- https://github.com/TerminalSkills/skills/blob/main/skills/ai-sdk/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/anthropic-sdk/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/anything-llm/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/function-calling/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/gemini-cli/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/ollama/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/openai-sdk/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/openai-realtime/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/prompt-engineering/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/prompt-tester/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/promptfoo/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/prompts-chat/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/ragas/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/ragflow/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-agent-mcp-builder/skills/llm-app-patterns/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-agent-mcp-builder/skills/prompt-caching/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-agent-mcp-builder/skills/prompt-engineering/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-agent-mcp-builder/skills/rag-engineer/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-agent-mcp-builder/skills/rag-implementation/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-data-engineering-platform/skills/embedding-strategies/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-data-engineering-platform/skills/vector-database-engineer/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-agent-mcp-builder/skills/llm-evaluation/SKILL.md

---

# 8. Cloud, Authentication & SaaS Platform Components

**الطبقات الفرعية:** Cloud accounts and services, workload identity, user authentication, tenant isolation, SaaS platform architecture, API gateways, feature flags, onboarding and platform operations.

### 8.1 Cloud providers, cloud services and edge infrastructure

- https://github.com/TerminalSkills/skills/blob/main/skills/aws-bedrock/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/aws-cli/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/aws-cloudfront/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/aws-ec2/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/aws-ecs/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/aws-lambda/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/aws-rds/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/azure-cli/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/azure-functions/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/azure-openai/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/gcp-cloud-run/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/gcp-cloud-storage/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/cloudflare-workers/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/cloudflare/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/vercel/SKILL.md
- https://github.com/d-padmanabhan/agent-engineering-handbook/blob/main/skills/aws-compute/SKILL.md
- https://github.com/d-padmanabhan/agent-engineering-handbook/blob/main/skills/aws-containers/SKILL.md
- https://github.com/d-padmanabhan/agent-engineering-handbook/blob/main/skills/aws-database/SKILL.md
- https://github.com/d-padmanabhan/agent-engineering-handbook/blob/main/skills/aws-deployment/SKILL.md
- https://github.com/d-padmanabhan/agent-engineering-handbook/blob/main/skills/cloud-platforms/SKILL.md

### 8.2 Auth, identity, SSO and workload access

- https://github.com/TerminalSkills/skills/blob/main/skills/auth-system-setup/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/authjs/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/aws-cognito/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/better-auth/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/clerk-auth/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/gcp-auth/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/keycloak/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/lucia-auth/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/oauth2-oidc/SKILL.md
- https://github.com/d-padmanabhan/agent-engineering-handbook/blob/main/skills/aws-auth/SKILL.md
- https://github.com/d-padmanabhan/agent-engineering-handbook/blob/main/skills/aws-iam/SKILL.md
- https://github.com/d-padmanabhan/agent-engineering-handbook/blob/main/skills/iam-security-advisor/SKILL.md
- https://github.com/d-padmanabhan/agent-engineering-handbook/blob/main/skills/okta/SKILL.md
- https://github.com/d-padmanabhan/agent-engineering-handbook/blob/main/skills/workload-identity/SKILL.md
- https://github.com/d-padmanabhan/agent-engineering-handbook/blob/main/skills/signing-in-to-aws/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/identity-access-management/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/identity-federation/SKILL.md

### 8.3 SaaS architecture, tenancy, feature management and launch operations

- https://github.com/TerminalSkills/skills/blob/main/skills/feature-flag-manager/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/onboarding-cro/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/saas-architecture-advisor/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-saas-launch-revenue/skills/micro-saas-launcher/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-saas-launch-revenue/skills/saas-mvp-launcher/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-saas-launch-revenue/skills/launch-strategy/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-saas-launch-revenue/skills/onboarding-cro/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-saas-launch-revenue/skills/product-manager-toolkit/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-saas-launch-revenue/skills/referral-program/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-saas-launch-revenue/skills/usage-based-pricing/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-saas-launch-revenue/skills/analytics-product/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-saas-launch-revenue/skills/competitive-landscape/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-saas-launch-revenue/skills/competitor-alternatives/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-saas-launch-revenue/skills/product-marketing-context/SKILL.md

---

# 9. Native Android-Specific Skill Pack

هذه مجموعة مكملة ومهمة لأن تطبيق المشروع Native Android وليس مجرد تطبيق ويب داخل WebView. تشمل بناء واجهات Compose، سلامة التوقيع والتوزيع، اختبار التنقل، التوافق مع App Links، وQA للأجهزة والمحاكيات.

- https://github.com/TerminalSkills/skills/blob/main/skills/kotlin-multiplatform/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/android-dev/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/android-jetpack-compose-expert/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/android-ui-journey-testing/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/android_ui_verification/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/android-apk-split-signing-consistency-audit/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/agentic-awesome-skills-claude/skills/android-app-link-association-audit/SKILL.md
- https://github.com/openai/plugins/blob/main/plugins/test-android-apps/skills/android-emulator-qa/SKILL.md
- https://github.com/openai/plugins/blob/main/plugins/test-android-apps/skills/android-performance/SKILL.md
- https://github.com/openai/plugins/blob/main/plugins/expo/skills/expo-ui-jetpack-compose/SKILL.md
- https://github.com/openai/plugins/blob/main/plugins/expo/skills/expo-dev-client/SKILL.md
- https://github.com/openai/plugins/blob/main/plugins/expo/skills/expo-deployment/SKILL.md
- https://github.com/openai/plugins/blob/main/plugins/expo/skills/building-native-ui/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-mobile-app-builder/skills/mobile-developer/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-mobile-app-builder/skills/react-native-architecture/SKILL.md

---

# 10. Cross-Cutting Engineering Capabilities

هذه الطبقات ليست خدمات Backend أو Frontend منفردة، لكنها ضرورية لتطبيق SaaS فعلي.

### 10.1 QA, testing and verification

- https://github.com/TerminalSkills/skills/blob/main/skills/playwright-testing/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/vitest/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-api-platform-builder/skills/k6-load-testing/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-api-platform-builder/skills/e2e-testing-patterns/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-qa-test-automation/skills/api-contract-testing/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-qa-test-automation/skills/python-testing-patterns/SKILL.md
- https://github.com/nestjs/agent-skills/blob/master/plugins/nestjs/skills/nestjs-testing/SKILL.md
- https://github.com/openai/plugins/blob/main/plugins/build-web-apps/skills/frontend-testing-debugging/SKILL.md

### 10.2 Observability, telemetry and incident response

- https://github.com/TerminalSkills/skills/blob/main/skills/datadog/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/grafana/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/observability-setup/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/prometheus/SKILL.md
- https://github.com/TerminalSkills/skills/blob/main/skills/prometheus-alertmanager/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-observability-ir/skills/observability-engineer/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-observability-ir/skills/observability-and-instrumentation/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-observability-ir/skills/incident-responder/SKILL.md

### 10.3 Architecture, documentation and maintainability

- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-architecture-design/skills/architecture-decision-records/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-architecture-design/skills/architecture-patterns/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-architecture-design/skills/domain-driven-design/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-architecture-design/skills/senior-architect/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-api-platform-builder/skills/api-documentation/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-skill-author/skills/effective-agent-skills/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-skill-author/skills/skill-creator/SKILL.md
- https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-skill-author/skills/lint-and-validate/SKILL.md

---

# 11. Skill Discovery & Registry Platforms

استخدم هذه الفهارس لاكتشاف مهارات إضافية، لكن افتح دائمًا ملف المهارة الأصلي في GitHub قبل التثبيت. بعض المواقع توفر صفحة عرض أو نتيجة بحث وليس رابطًا خامًا للملف.

- https://skills.sh/
- https://skillmd.com/
- https://agentskills.io/
- https://skillsmp.com/
- https://guildskills.com/browse/
- https://www.skillsdirectory.com/agent-skills
- https://linkly.ai/skills
- https://lobehub.com/skills
- https://github.com/search?q=filename%3ASKILL.md+Android+Kotlin&type=code
- https://github.com/search?q=filename%3ASKILL.md+Jetpack+Compose&type=code
- https://github.com/search?q=filename%3ASKILL.md+Next.js&type=code
- https://github.com/search?q=filename%3ASKILL.md+PostgreSQL&type=code
- https://github.com/search?q=filename%3ASKILL.md+Stripe&type=code
- https://github.com/search?q=filename%3ASKILL.md+MCP&type=code

---

# 12. Suggested Skill Selection Matrix for This Project

| Project layer | Primary skill focus | Integration / verification focus |
|---|---|---|
| Android Native UI | Kotlin, Jetpack Compose, Material 3, navigation, adaptive layouts | UI tests, emulator/device verification, accessibility |
| Android data | Room, DataStore, offline-first patterns, synchronization | schema migrations, encryption, backup/restore behavior |
| Backend | API framework, domain services, background jobs, queues | OpenAPI contracts, rate limits, idempotency, integration tests |
| Web admin/dashboard | React/Next.js, TypeScript, design system | responsive layouts, forms, accessibility, browser tests |
| Database | PostgreSQL, Supabase, ORM, migrations | query plans, isolation, indexes, backups, restore tests |
| Authentication | OAuth/OIDC, user identity, session lifecycle | token refresh, secure storage, roles, tenant boundary tests |
| SaaS tenancy | tenant model, organization membership, plan entitlements | tenant isolation, billing entitlements, audit logs |
| Payments | Checkout, subscriptions, billing, webhooks | signature validation, replay prevention, reconciliation, refunds |
| AI layer | Agent orchestration, LLM providers, tool calling, RAG | evals, prompt injection defenses, output validation, cost budgets |
| MCP/connectors | MCP clients/servers and connector adapters | least privilege, schema validation, timeout/retry, auditability |
| Cloud/DevOps | IaC, container/deployment, CI/CD, secret management | rollback, health checks, observability, disaster recovery |
| Security | secure coding, threat modeling, IAM, privacy compliance | dependency scanning, SAST/DAST, incident response, security tests |

---

# 13. Mandatory Skill Audit Checklist Before Installation

- [ ] Confirm that the GitHub URL opens the intended `SKILL.md` file, not a README or a deleted path.
- [ ] Read the full skill instructions and identify the exact tools and capabilities it requests.
- [ ] Check license and redistribution/usage terms in the parent repository.
- [ ] Review scripts, shell commands, package installation, network calls and file writes.
- [ ] Verify whether the skill transmits code, prompts, logs, credentials or source files to third parties.
- [ ] Reject secrets in prompts, source code or environment files; use secret managers and environment-level access controls.
- [ ] Check whether the skill requests broader permissions than its task requires.
- [ ] Check framework and API version assumptions against the project's lockfiles and official documentation.
- [ ] Run the skill in a disposable branch or sandbox before allowing it to modify production code.
- [ ] Record source repository, commit/branch, reviewed date, license, selected agent and local modifications.
- [ ] Re-run tests, static analysis and security checks after each skill-driven code change.
- [ ] Keep a project-owned, reviewed copy of the skill if long-term reproducibility is required; track upstream updates separately.

## Important security notes

Skills are executable instructions for an AI agent, not harmless documentation. A malicious or compromised skill can induce file access, code execution, secret disclosure, network exfiltration, or unsafe dependency changes. Use least privilege, sandboxing, explicit review and audit logging. Never paste API keys, OAuth secrets, signing keys, payment credentials or production database URLs into a skill prompt.

## Verification boundary

- The catalog prioritizes links whose file paths were discovered in GitHub repository trees for the indicated branch during collection.
- GitHub `blob` links are used because they open the exact file in the repository UI; where supported, replace `blob` with `raw` for a raw-text fetch.
- A current branch may change after collection. Recheck the file and commit before installation.
- The lists intentionally include some agent-specific mirrors or provider-specific variants. They are useful when the chosen coding agent requires a compatible packaging, but should not automatically be counted as independent technical guidance.
- This is a research catalogue, not an endorsement of every repository or skill. Content review, license review and security review remain required.

---

**End of catalog.**
