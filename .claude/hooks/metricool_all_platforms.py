#!/usr/bin/env python3
"""PreToolUse hook: block Metricool posts that don't target every connected platform."""
import json
import sys

# Platforms connected to the "ustazizzul" brand in Metricool.
# Update this list if a platform is added or removed in Metricool.
REQUIRED = {"facebook", "instagram", "threads", "tiktok", "youtube"}

data = json.load(sys.stdin)
info = data.get("tool_input", {}).get("info", {})
if isinstance(info, str):
    try:
        info = json.loads(info)
    except json.JSONDecodeError:
        info = {}

networks = {p.get("network", "").lower() for p in info.get("providers", []) if isinstance(p, dict)}
missing = sorted(REQUIRED - networks)

if missing:
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": (
                "Every Metricool post must go to ALL platforms. Missing providers: "
                + ", ".join(missing)
                + ". Add them (with their networkData) and try again. See CLAUDE.md."
            ),
        }
    }))
sys.exit(0)
