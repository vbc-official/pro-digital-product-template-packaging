#!/usr/bin/env python3
"""Python runner and input validator for pro-digital-product-template-packaging."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "493",
  "slug": "pro-digital-product-template-packaging",
  "title": "Packaging Templates, Notion Systems, and Digital Downloads for Sale",
  "description": "Turns messy personal workflows, Notion systems, spreadsheets, or code boilerplates into polished, self-serve digital products with clear documentation, pricing tiers, and checkout funnels.",
  "category": "Career, Productivity & Creator",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Core Asset / System",
      "detail": "What is being packaged (Notion workspace, spreadsheet, Obsidian vault, Figma UI kit, code boilerplate)."
    },
    {
      "field": "Target Buyer & Problem",
      "detail": "Who buys this and what painful manual process it replaces."
    },
    {
      "field": "Platform & Delivery Method",
      "detail": "Selling platform (Gumroad, Lemon Squeezy, Shopify) and target price range."
    },
    {
      "field": "Support Tolerance",
      "detail": "Whether offering pure self-serve or higher-ticket setup/customization tiers."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Strip Complexity and Polish the Core Asset",
      "actions": [
        "Audit the system and remove 30% of niche personal clutter so the core workflow is intuitive.",
        "Add realistic sample entries so buyers immediately see how dashboards, formulas, or layouts look in action."
      ]
    },
    {
      "stepTitle": "Build the 'Start Here' & Quick-Start Guide",
      "actions": [
        "Create a prominent 'Start Here' block with a 3-step setup checklist and a 3-to-5-minute Loom walkthrough.",
        "Add clear inline tooltips or callouts explaining non-obvious formulas or automations."
      ]
    },
    {
      "stepTitle": "Design Tiered Packaging & Pricing",
      "actions": [
        "Structure 2-3 clear tiers: Essential ($19-$39), Pro + Video Guide/Bonuses ($49-$99), or Team/Commercial License.",
        "Include an optional free lead-magnet mini-template to feed the email list."
      ]
    },
    {
      "stepTitle": "Craft High-Converting Storefront Copy & Visuals",
      "actions": [
        "Write storefront copy: Pain Hook -> Visual GIFs/Mockups -> What's Inside -> Who It's For/Not For -> FAQ.",
        "Test the duplicate/download link in an incognito browser to confirm zero permission errors."
      ]
    },
    {
      "stepTitle": "Set Up Post-Purchase Email & Review Loop",
      "actions": [
        "Configure an automated post-purchase email delivering setup tips at Day 1 and requesting a rating/testimonial at Day 7.",
        "Track common buyer questions and fold answers into the 'Start Here' guide to cut support to near zero."
      ]
    }
  ],
  "rules": [
    "5-Minute Setup Rule: Any digital template requiring >5 minutes of configuration loses >50% of buyers to frustration.",
    "3-Tier Anchoring: Offering a Pro tier at ~2x Base price boosts total revenue per visitor by anchoring value.",
    "Incognito QA Gate: Always verify duplicate/download permissions from an unauthenticated browser before sharing the link."
  ],
  "pitfalls": [
    "Shipping an empty blank template that looks broken and intimidating on first open.",
    "Forgetting to remove personal API keys, real client names, or private notes before duplicating.",
    "Pricing everything at $5, requiring thousands of sales to make meaningful income.",
    "Writing feature lists ('Includes 12 views') without showing real screenshots or use-case outcomes."
  ],
  "checklist": [
    "Productization cleanup & sample-data polish checklist.",
    "'Start Here' onboarding block & 3-minute Loom script.",
    "Tiered pricing & storefront landing page copy template.",
    "Pre-launch incognito QA & post-purchase email sequence."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
