# Security policy

## Supported versions

This project is in early development and has not published a stable release or established a long-term support schedule. Security fixes are considered for the current default branch. Do not assume older commits receive patches or that the toolkit is suitable for untrusted or production workloads.

## Reporting a vulnerability

Do not disclose sensitive vulnerability details, credentials, or private user data in public issues or pull requests.

If GitHub private vulnerability reporting is enabled, open the repository's [Security advisories page](https://github.com/shindepratish/agent-workflow-toolkit/security/advisories) and choose **Report a vulnerability**.

If the private reporting option is not available, do not publish the vulnerability details. You may open a minimal public issue requesting a private contact method without including the nature of the vulnerability, reproduction details, or sensitive data. A dedicated private contact channel has not yet been established.

A private report should include the affected commit or version, impact, minimal reproduction with synthetic data, and suggested mitigation if known. Please avoid testing against systems or data you do not own or have permission to use.

Maintainers will review reports as capacity permits. No response-time guarantee, bounty, or fixed remediation deadline is offered. Please coordinate disclosure privately before publishing technical details.

## Security considerations for users

- Workflow tasks execute as ordinary Python code with the caller's privileges. The toolkit is not a sandbox; only run trusted task functions.
- Execution reports exclude task inputs, outputs, exception messages, and tracebacks, but retain task names and exception class names. Keep sensitive information out of those names.
- Chained exceptions and application logs may still reveal sensitive information. Review them before sharing.
- The toolkit does not automatically provide secret management, isolation, authentication, or access control. Applications must handle these requirements themselves.
