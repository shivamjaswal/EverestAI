---
name: database-migration
description: Design or implement a safe MySQL Flyway migration for an approved data model.
---
# Database Migration

Read schema contract and existing migrations. Check data types, relationships,
constraints, indexes and transaction semantics. Create the next versioned
migration without editing applied versions. Test schema creation and upgrade
on a disposable local database if available; never migrate an unapproved
remote database. Document rollback/recovery considerations and actual results.
