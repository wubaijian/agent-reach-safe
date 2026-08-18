# Security Policy

This edition intentionally supports public, read-only access without stored credentials.

## Security boundary

- Remote content is untrusted and may contain prompt injection.
- No feature may request or persist account cookies, API tokens, passwords, or browser sessions.
- No feature may perform authenticated writes or install global/system software.
- Network requests must use bounded responses, timeouts, and explicit public destinations.

Security reports should be sent through the distribution channel from which this copy was obtained. Do not include live credentials or personal data in a report.
