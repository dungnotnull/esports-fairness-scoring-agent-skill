# Security Policy

## Supported Versions

| Version | Supported Until |
|---------|----------------|
| 1.0.x | Current release |
| < 1.0 | Unsupported |

## Reporting a Vulnerability

The esports-fairness-scoring team takes security seriously. If you discover a security vulnerability, please report it responsibly.

### How to Report

**DO NOT** file a public issue. Instead, send your report privately:

1. **Email**: security@972026.org
2. **Subject**: [Security] esports-fairness-scoring vulnerability report
3. **Include**:
   - Description of the vulnerability
   - Steps to reproduce
   - Potential impact
   - Suggested fix (if known)

### What to Expect

- **Confirmation**: We will acknowledge receipt within 48 hours
- **Assessment**: We will assess the severity and determine remediation timeline
- **Coordination**: We will coordinate disclosure if the vulnerability affects dependent projects
- **Disclosure**: We will notify users of the fix via security advisory and release notes

### Response Timeline

| Severity | Initial Response | Fix Timeline |
|----------|-----------------|--------------|
| Critical | 24 hours | 48 hours |
| High | 48 hours | 1 week |
| Medium | 3 days | 2 weeks |
| Low | 1 week | Next release |

### Security Best Practices

This project follows these security practices:

1. **Dependencies**: Regular updates and vulnerability scanning
2. **Data Handling**: No sensitive data storage; ephemeral processing only
3. **Input Validation**: All inputs validated at quality gates
4. **Access Control**: Knowledge base is read-only during analysis
5. **Crawl Pipeline**: SHA256 deduplication prevents data injection

### Known Security Considerations

This skill processes tournament rules and data from external sources. Users should:

- Verify data from untrusted sources
- Not use this skill for compliance-critical decisions without review
- Keep the knowledge base updated for latest security research

### Dependency Security

We monitor dependencies for vulnerabilities and update regularly. Current dependencies:

- `requests>=2.31.0` - HTTP library with security updates
- `feedparser>=6.0.10` - RSS/Atom feed parsing
- `python-dateutil>=2.8.2` - Date parsing utilities
- `crawl4ai>=0.3.0` - Web crawling (reviewed for security)

### Security Audits

This project has not undergone a formal security audit. Contributions for security improvements are welcome.

## Receiving Security Notifications

To receive security notifications:

1. Watch this repository on GitHub
2. Enable "Security alerts" in repository settings
3. Monitor [CHANGELOG.md](CHANGELOG.md) for security updates

## Security-related Features

The skill includes security-conscious design:

- **Graceful degradation**: Falls back safely if sources fail
- **No code execution**: Read-only operations; no arbitrary code execution
- **Evidence traceability**: All claims must be sourced or flagged
- **Disclosure requirements**: Mandatory risk/limitation disclosure

## Contact

For security questions not related to vulnerabilities:
- Open a GitHub Discussion with the "security" tag
- Email: security@972026.org

## License

Security vulnerability disclosures are made under the terms of the [MIT License](LICENSE).
