# Security Policy

## Supported Versions

Currently supported versions with security updates:

| Version | Supported          |
| ------- | ------------------ |
| 1.0.x   | :white_check_mark: |

## Reporting a Vulnerability

If you discover a security vulnerability, please follow these steps:

1. **DO NOT** create a public GitHub issue
2. Email the maintainers privately with details
3. Include:
   - Description of the vulnerability
   - Steps to reproduce
   - Potential impact
   - Suggested fix (if any)

We will respond within 48 hours and work with you to address the issue.

## Security Best Practices

### For Users

1. **Environment Variables**: Never commit `.env` files containing sensitive data
2. **Secret Key**: Generate a strong SECRET_KEY for production
3. **Debug Mode**: Always set `DEBUG=False` in production
4. **HTTPS**: Use HTTPS in production environments
5. **Database**: Use strong database passwords
6. **Updates**: Keep Django and dependencies up to date

### For Contributors

1. Never hardcode sensitive information
2. Use environment variables for configuration
3. Follow Django security best practices
4. Validate and sanitize all user inputs
5. Use Django's built-in security features (CSRF, XSS protection)
6. Review code for SQL injection vulnerabilities
7. Test authentication and authorization thoroughly

## Known Security Considerations

### Development vs Production

This project includes a development SECRET_KEY in `settings.py` for easy setup. 

**IMPORTANT**: Before deploying to production:
- Generate a new SECRET_KEY
- Store it in environment variables
- Never commit the production key to version control
- Set `DEBUG=False`
- Configure `ALLOWED_HOSTS` properly
- Use a production-grade database (PostgreSQL recommended)

### Recommended Production Settings

```python
# settings.py for production
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com']
SECRET_KEY = os.environ.get('SECRET_KEY')

# Security headers
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
```

## Security Updates

Security updates will be released as soon as possible after a vulnerability is confirmed and fixed.

## Acknowledgments

We appreciate responsible disclosure of security vulnerabilities.