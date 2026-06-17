# Security Policy

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 1.0.x   | :white_check_mark: |
| 0.1.x   | :x:                |

## Reporting a Vulnerability

We take the security of SentimentScope seriously. If you have discovered a security vulnerability, please report it to us as soon as possible.

### How to Report

**Please do not report security vulnerabilities through public GitHub issues.**

Instead, please send an email to [your-email@example.com] with:

- A description of the vulnerability
- Steps to reproduce the issue
- Possible impact of the vulnerability
- Any suggested fixes or mitigations

### What to Expect

- **Acknowledgment**: We will acknowledge receipt of your vulnerability report within 48 hours
- **Investigation**: We will investigate the issue and determine its impact
- **Updates**: We will keep you informed about our progress
- **Resolution**: Once the issue is resolved, we will notify you
- **Credit**: With your permission, we will credit you for the discovery

### Disclosure Policy

- We will coordinate with you on the public disclosure timeline
- We aim to disclose vulnerabilities within 90 days of discovery
- We will provide credit to reporters who wish to be identified

## Security Best Practices

### For Users

- Keep your dependencies up to date
- Use virtual environments to isolate dependencies
- Never commit sensitive data or credentials
- Use environment variables for configuration
- Regularly update to the latest version

### For Contributors

- Never commit secrets, API keys, or credentials
- Use `.env` files for local configuration (never commit them)
- Follow the principle of least privilege
- Validate all inputs
- Keep dependencies updated

## Known Security Considerations

- This application processes user input text
- No authentication or authorization is implemented (CLI tool)
- Dataset files should be handled according to their respective licenses
- No network connections are made by the application

## Contact

For security-related questions or concerns, please contact:

- Email: [your-email@example.com]
- GitHub: [@yourusername](https://github.com/yourusername)

Thank you for helping keep SentimentScope secure!