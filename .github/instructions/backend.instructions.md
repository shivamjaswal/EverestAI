---
applyTo: "backend/**"
---

# Java and Spring Boot
Use the approved Java/Spring Boot/Maven versions and Maven wrapper.
Organize by feature or agreed layers; keep controllers thin. Use constructor
injection, DTOs, Bean Validation, transaction boundaries in services, explicit
authorization, and a standard error response. Avoid N+1 queries and unbounded
lists; use pagination where needed. Avoid unnecessary abstraction. Map
domain errors appropriately; never expose stack traces or passwords.
Run Maven verify using the OS-appropriate wrapper; report failures.
