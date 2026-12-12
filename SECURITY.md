# Security Policy

## Supported Versions

| Version | Supported |
|---------|-----------|
| 1.0.x   | Yes       |

## Reporting a Vulnerability

If you discover a security vulnerability in Forge, please report it responsibly:

1. **Do not** open a public GitHub issue.
2. Email **mansianilpatil2425@gmail.com** with a description of the vulnerability.
3. Include steps to reproduce, if possible.
4. Allow up to 48 hours for an initial response.

## Security Measures

Forge implements the following security controls:

- **Rate limiting** — 60 requests/minute per IP via SlowAPI
- **CORS** — Configurable allowed origins
- **Security headers** — X-Content-Type-Options, X-Frame-Options, X-XSS-Protection, Referrer-Policy, Permissions-Policy
- **Input validation** — Pydantic schemas on all API endpoints
- **Prompt injection detection** — 14 regex patterns for common LLM attack vectors
- **PII redaction** — SSN, email, phone, credit card, IP address detection and masking
- **Budget controls** — Per-session token and cost limits to prevent runaway LLM spend
- **No secrets in code** — API keys loaded from environment variables only
