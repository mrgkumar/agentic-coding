#!/usr/bin/env bash
set -euo pipefail

# ==============================================================================
# Antigravity Coaching Plugin Installer
# Repository: https://github.com/mrgkumar/agentic-coding
# ==============================================================================

REPO_URL="https://github.com/mrgkumar/agentic-coding.git"
PLUGIN_NAME="agentic-coding"

GLOBAL_DIR="${HOME}/.gemini/config/plugins/${PLUGIN_NAME}"
LOCAL_DIR="$(pwd)/.agents/plugins/${PLUGIN_NAME}"

TARGET_MODE="${1:-global}"

echo "========================================================"
echo " Antigravity Socratic Coaching Plugin Installer"
echo "========================================================"

if [ "$TARGET_MODE" = "local" ]; then
    DEST_DIR="$LOCAL_DIR"
    echo "Installing locally for current project: ${DEST_DIR}"
else
    DEST_DIR="$GLOBAL_DIR"
    echo "Installing globally for all Antigravity projects: ${DEST_DIR}"
fi

# Detect whether we are running inside a cloned repository
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

mkdir -p "$(dirname "$DEST_DIR")"

if [ -f "${SCRIPT_DIR}/plugin.json" ]; then
    echo "Copying plugin from local repository..."
    mkdir -p "$DEST_DIR"
    cp -r "${SCRIPT_DIR}/"* "$DEST_DIR/"
else
    echo "Cloning plugin from ${REPO_URL}..."
    if [ -d "$DEST_DIR/.git" ]; then
        echo "Updating existing installation in ${DEST_DIR}..."
        git -C "$DEST_DIR" pull --ff-only
    else
        rm -rf "$DEST_DIR"
        git clone --depth 1 "$REPO_URL" "$DEST_DIR"
    fi
fi

echo "--------------------------------------------------------"
echo "✔ Successfully installed ${PLUGIN_NAME} into:"
echo "  ${DEST_DIR}"
echo ""
echo "Included Skills:"
echo "  • @problem-framer       - Turn vague ideas into precise problem specs"
echo "  • @solution-planner     - Decompose specs into micro-milestones"
echo "  • @implementation-coach - TDD micro-steering & 30-line rule"
echo "  • @debug-coach          - Hypothesis-driven systematic debugging"
echo "  • @verification-coach   - Adversarial edge-case & boundary audits"
echo ""
echo "Workshop Materials:"
echo "  • exercises/            - Hands-on drills 01-05 & Capstone (Python & Node.js)"
echo "  • WORKSHOP.md           - Participant workbook & cheat sheet"
echo "  • FACILITATOR_GUIDE.md  - Instructor guide & pacing blueprint"
echo ""
echo "Restart or reload your Antigravity agent to begin using the skills!"
echo "========================================================"
