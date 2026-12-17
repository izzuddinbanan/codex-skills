---
name: engineering-delivery
description: Trace and verify cross-layer delivery in existing web applications and deployments. Use for Laravel API and queue changes, MySQL migrations, frontend-to-backend integration, deployment diagnosis, or semak flow API, SQL dan rollout. Focus on system boundaries and evidence for correctness.
---

# Engineering delivery

Map only the affected path from entry point through authorization, validation, state changes, asynchronous work, and user-visible results. Inspect current code, configuration and existing records or contracts before assuming behavior. Use an installed debugging or delivery workflow for execution when applicable.

- **Frontend**. For Blade, Vue and React, trace route, component state, request serialization, and API errors. Stay within the existing Vite, CSS and component stack. Measure load and interaction bottlenecks before adding dependencies.
- **API and jobs**. Check tenant scope, authorization, validation and backward compatibility. For callbacks, authenticate the sender and test retry, replay, duplicate delivery, and out-of-order events with synthetic inputs. Match queue retry, worker timeout, scheduler and idempotency behavior to transaction boundaries. Keep secrets and sensitive payloads out of logs.
- **MySQL**. Preview affected rows using the write predicate. Check indexes and query plans against representative cardinality. Validate constraints, existing data, locks, concurrent writes and recovery when expanding a schema. Use transactions for atomic data changes where supported and verify expected row counts.
- **Architecture**. Capture the affected contracts, ownership, failure modes, decision and tradeoffs when a decision spans boundaries. Prefer existing service boundaries until concrete requirements justify new ones.
- **Deployments**. Trace source ref to CI build, image digest, configuration and running workload. For Docker, Kubernetes, Helm and reverse proxies, inspect the effective configuration and dependency health before proposing a scoped rollout. Treat committing code, deploying it, and seeing it work in the target environment as distinct verification steps.
- **Verification**. Run focused framework tests (PHPUnit or Pest where configured), API contract checks or browser tests through the normal entry point. Prioritize authorization, older data, retry and partial failure when affected. Record source, tests, runtime and browser evidence separately.
