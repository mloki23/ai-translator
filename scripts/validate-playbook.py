"""
validate-playbook.py
Validates a generated AI Translator playbook against quality standards.

Usage:
    python validate-playbook.py <path-to-playbook.md>
    python validate-playbook.py <path-to-playbook.md> --strict

Exit codes:
    0 — all checks passed
    1 — validation issues found
"""

import sys
import re
from pathlib import Path


REQUIRED_SECTIONS = [
    "Executive Summary",
    "Business Profile",
    "How You Spend Your Time",
    "Recommended AI Implementations",
    "Quick Win",
    "90-Day Implementation Roadmap",
    "Tools Summary",
    "Avoiding Common AI Mistakes",
    "When to Re-Audit",
]

GENERIC_PHRASES = [
    "you could use ai for",
    "consider using ai",
    "might help with",
    "look into ai",
    "some ai tool",
    "various ai tools",
    "ai can help with",
    "there are tools available",
]


def check_required_sections(content: str) -> list[str]:
    issues = []
    for section in REQUIRED_SECTIONS:
        if section.lower() not in content.lower():
            issues.append(f"Missing required section: '{section}'")
    return issues


def check_recommendations(content: str, strict: bool = False) -> list[str]:
    issues = []
    recommendations = re.findall(
        r"### Recommendation #(\d+).*?(?=### Recommendation #\d+|## \d+\.|$)",
        content,
        re.DOTALL,
    )

    if not recommendations:
        issues.append("No recommendations found. Expected '### Recommendation #N' headings.")
        return issues

    rec_count = len(recommendations)
    if rec_count > 6:
        issues.append(
            f"Too many recommendations: {rec_count}. Maximum allowed is 6."
        )

    # Re-extract with full content for validation
    rec_blocks = re.findall(
        r"(### Recommendation #\d+.*?)(?=### Recommendation #\d+|## \d+\.|$)",
        content,
        re.DOTALL,
    )

    for i, rec in enumerate(rec_blocks, 1):
        if "$" not in rec:
            issues.append(f"Recommendation #{i}: no pricing information found")
        if not re.search(r"\d+\s*hours?\/week|\d+\s*hrs?\/week", rec, re.IGNORECASE):
            issues.append(f"Recommendation #{i}: no time savings estimate (e.g. '3 hours/week')")
        if "http" not in rec.lower():
            issues.append(f"Recommendation #{i}: no URL found — every tool needs a verified link")
        if strict and "real user says" not in rec.lower():
            issues.append(f"Recommendation #{i}: no user quote found (--strict mode)")

    return issues


def check_quick_wins(content: str) -> list[str]:
    issues = []
    qw_match = re.search(
        r"## \d+\. Quick Win.*?(?=## \d+\.)",
        content,
        re.DOTALL | re.IGNORECASE,
    )
    if not qw_match:
        issues.append("Quick Wins section not found")
        return issues

    qw_text = qw_match.group(0)
    if "free" not in qw_text.lower() and "$0" not in qw_text:
        issues.append("Quick Wins section: no free items found — at least one must be free")

    quick_win_count = len(re.findall(r"### Quick Win #\d+|### Quick Win:", qw_text))
    if quick_win_count < 2:
        issues.append(
            f"Quick Wins section: only {quick_win_count} quick win(s) found — minimum 2 required"
        )

    return issues


def check_roadmap(content: str) -> list[str]:
    issues = []
    roadmap_match = re.search(
        r"90-Day Implementation Roadmap.*?(?=## \d+\.)",
        content,
        re.DOTALL | re.IGNORECASE,
    )
    if not roadmap_match:
        issues.append("90-Day Implementation Roadmap section not found")
        return issues

    roadmap_text = roadmap_match.group(0)

    # Check for specific items rather than generic instructions
    generic_roadmap = ["keep going", "continue implementing", "add more tools", "review progress"]
    for phrase in generic_roadmap:
        if phrase in roadmap_text.lower():
            issues.append(
                f"Roadmap contains generic item '{phrase}' — items must be specific to this engagement"
            )

    # Check for phase structure
    for phase in ["Week 1", "Week 3", "Month 2"]:
        if phase.lower() not in roadmap_text.lower():
            issues.append(f"Roadmap missing '{phase}' phase")

    # Check for checkbox items
    checkbox_count = roadmap_text.count("- [ ]")
    if checkbox_count < 4:
        issues.append(
            f"Roadmap has only {checkbox_count} checkbox items — expected at least 4 specific actions"
        )

    return issues


def check_tools_summary(content: str) -> list[str]:
    issues = []
    tools_match = re.search(
        r"## \d+\. Tools Summary.*?(?=## \d+\.)",
        content,
        re.DOTALL | re.IGNORECASE,
    )
    if not tools_match:
        issues.append("Tools Summary section not found")
        return issues

    tools_text = tools_match.group(0)
    if "$" not in tools_text:
        issues.append("Tools Summary: no pricing found — must include monthly cost per tool")
    if "total monthly" not in tools_text.lower() and "total annual" not in tools_text.lower():
        issues.append("Tools Summary: no total cost line found")

    return issues


def check_generic_language(content: str) -> list[str]:
    issues = []
    for phrase in GENERIC_PHRASES:
        count = content.lower().count(phrase)
        if count > 0:
            issues.append(
                f"Generic language detected: '{phrase}' appears {count} time(s). "
                "Replace with specific tool names and actions."
            )
    return issues


def check_currency(content: str) -> list[str]:
    issues = []
    has_dollar = "$" in content
    has_currency_code = any(
        code in content.upper() for code in ["AUD", "USD", "GBP", "EUR", "NZD", "CAD"]
    )
    if has_dollar and not has_currency_code:
        issues.append(
            "Currency not specified: $ symbol found but no currency code (AUD/USD/GBP etc.). "
            "Specify currency for all monetary values."
        )
    return issues


def check_file_naming(filepath: str) -> list[str]:
    issues = []
    path = Path(filepath)
    if not path.name.startswith("AI-Playbook-"):
        issues.append(
            f"File naming: expected 'AI-Playbook-[Business]-[Date].md', got '{path.name}'"
        )
    return issues


def check_placeholder_text(content: str) -> list[str]:
    issues = []
    # Remove markdown links first: [text](url) → kept as-is, they're not placeholders
    content_no_links = re.sub(r'\[([^\]]+)\]\([^)]+\)', '', content)
    placeholders = re.findall(r"\[(?!Optional)[^\]]+\]", content_no_links)
    real_placeholders = [p for p in placeholders if len(p) > 3]
    if real_placeholders:
        sample = real_placeholders[:5]
        issues.append(
            f"Unfilled placeholder text found ({len(real_placeholders)} total). "
            f"Samples: {', '.join(sample)}"
        )
    return issues


def validate_playbook(filepath: str, strict: bool = False) -> list[str]:
    """Validate a generated playbook. Returns list of issues found."""
    path = Path(filepath)
    if not path.exists():
        return [f"File not found: {filepath}"]
    if path.suffix.lower() != ".md":
        return [f"Expected a .md file, got: {path.suffix}"]

    content = path.read_text(encoding="utf-8")
    if len(content) < 1000:
        return ["Playbook appears incomplete — file is too short (under 1,000 characters)"]

    issues = []
    issues.extend(check_file_naming(filepath))
    issues.extend(check_required_sections(content))
    issues.extend(check_recommendations(content, strict=strict))
    issues.extend(check_quick_wins(content))
    issues.extend(check_roadmap(content))
    issues.extend(check_tools_summary(content))
    issues.extend(check_generic_language(content))
    issues.extend(check_currency(content))
    issues.extend(check_placeholder_text(content))

    return issues


def main():
    if len(sys.argv) < 2:
        print("Usage: python validate-playbook.py <path-to-playbook.md> [--strict]")
        print()
        print("Options:")
        print("  --strict    Enable additional checks (user quotes per recommendation)")
        sys.exit(1)

    filepath = sys.argv[1]
    strict = "--strict" in sys.argv

    print(f"Validating: {filepath}")
    if strict:
        print("Mode: strict")
    print()

    issues = validate_playbook(filepath, strict=strict)

    if issues:
        print(f"❌ Validation failed — {len(issues)} issue(s) found:\n")
        for i, issue in enumerate(issues, 1):
            print(f"  {i}. {issue}")
        print()
        print("Fix these issues before delivering the playbook to the client.")
        sys.exit(1)
    else:
        print("✓ Playbook passed validation — ready for delivery")
        sys.exit(0)


if __name__ == "__main__":
    main()
