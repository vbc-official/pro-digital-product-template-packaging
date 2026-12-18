#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
