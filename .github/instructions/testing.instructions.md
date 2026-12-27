---
applyTo: "**/src/test/**,frontend/**/*.test.*,frontend/**/*.spec.*"
---

# Testing
Use behavior-based tests and deterministic fixtures. Include positive and
negative cases, validation, authorization and important boundaries.
JUnit/Mockito for unit tests, suitable integration tests for database/API,
Vitest/React Testing Library for UI. Use real integration environment where
needed. Do not mock the behavior under test or remove a failing assertion to
pass. Never claim coverage or success without actual execution/output.
