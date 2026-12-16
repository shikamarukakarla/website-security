# Report notes

Do not invent SSL Labs or SecurityHeaders grades. Complete the evidence worksheet from the scanner pages and save screenshots with domain-specific filenames.

Two example improvement recommendations for a website that has weaker results:
1. Disable obsolete TLS 1.0/1.1 and configure TLS 1.2/1.3 with modern cipher suites; renew/maintain a valid certificate chain.
2. Deploy and test security headers appropriate to the application, especially Strict-Transport-Security, Content-Security-Policy, X-Content-Type-Options, and frame protection (frame-ancestors or X-Frame-Options).

Select the actual weakest website only after comparing all three completed scans. Recommendations are generic defensive hardening advice, not a claim that a specific website is vulnerable.
