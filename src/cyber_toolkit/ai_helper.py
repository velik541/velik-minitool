from __future__ import annotations


def build_ai_analysis_prompt(content: str) -> str:
    trimmed = content[:4000]

    return f"""
You are a defensive cybersecurity analyst.

Analyze the following technical data and produce a clear report.

Required report structure:
1. Short summary
2. Important findings
3. Possible risks
4. Recommended defensive actions
5. What should be checked next

Important rules:
- Do not provide offensive exploitation instructions.
- Focus on defensive investigation and system hardening.
- Be precise and practical.

Technical data:
---
{trimmed}
---
""".strip()
