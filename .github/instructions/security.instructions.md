---
applyTo: "**"
---

# Security baseline
Validate server-side inputs and enforce authorization at the resource/action
level, not only in the UI. Use password hashing through an approved library
if passwords are required; never log or return credentials/tokens. Configure
CORS and CSRF according to the chosen auth mechanism; do not disable them
indiscriminately. Use secure cookie attributes if cookie-based auth, and
consider XSS/CSRF risks. Use safe queries, least privilege, environment-driven
secrets, dependency review and negative permission tests. No hardcoded admin
credentials; document any local-only seed data and avoid production use.
