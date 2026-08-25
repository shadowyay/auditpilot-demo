# auditpilot-demo

A small sample service used to demonstrate AuditPilot's SOC 2 control checks.

The `main` branch is deliberately compliant: pinned container images, SHA-pinned
GitHub Actions, no committed credentials, and authentication on every route.

Open pull requests against this repository deliberately introduce control
violations so the scanner has something real to find. **Nothing here is
production code and no credential in this repository is real.**
