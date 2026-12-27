---
applyTo: "**/db/migration/**"
---

# Database migrations
Use versioned Flyway SQL migrations, appropriate primary and foreign keys,
unique constraints and indexes based on real query patterns. Preserve existing
data. Never change an applied migration; append a new migration instead.
Disable automatic destructive schema generation in production. Use
parameterized queries via JPA or prepared statements. Verify against MySQL.
