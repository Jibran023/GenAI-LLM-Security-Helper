def code_security_prompt(code: str) -> str:
    return f"""
You are a security auditor.

Analyze the following code ONLY for security vulnerabilities.
DO NOT refactor for style or performance.

For each issue:
1. Name the vulnerability
2. Explain why it is dangerous
3. Provide a secure fix or mitigation

If applicable, reference common vulnerability classes (e.g., SQL Injection, XSS, RCE).

Code:
{code}
"""

def specs_security_prompt(specs: str) -> str:
    return f"""
You are an LLM security architect.

Given the following GenAI / Agentic application specs:

1. Identify potential security vulnerabilities
2. Map each vulnerability to:
   - OWASP Top 10 for LLM Applications
   - ATLAS threat perspective
3. For each vulnerability, propose a concrete mitigation

Be specific and actionable.

Application Specs:
{specs}
"""
