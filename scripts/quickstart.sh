#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="493"
SKILL_SLUG="pro-digital-product-template-packaging"
REPO_URL="https://github.com/vbc-official/pro-digital-product-template-packaging.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Core Asset / System" "What is being packaged (Notion workspace, spreadsheet, Obsidian vault, Figma UI kit, code boilerplate)."
  printf '  - %s: %s\n' "Target Buyer & Problem" "Who buys this and what painful manual process it replaces."
  printf '  - %s: %s\n' "Platform & Delivery Method" "Selling platform (Gumroad, Lemon Squeezy, Shopify) and target price range."
  printf '  - %s: %s\n' "Support Tolerance" "Whether offering pure self-serve or higher-ticket setup/customization tiers."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Productization cleanup & sample-data polish checklist."
  printf '%s\n' "2. [ ] 'Start Here' onboarding block & 3-minute Loom script."
  printf '%s\n' "3. [ ] Tiered pricing & storefront landing page copy template."
  printf '%s\n' "4. [ ] Pre-launch incognito QA & post-purchase email sequence."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
