[**English**](README.md) · [简体中文](README.zh-CN.md) · [한국어](README.ko.md) · [Русский](README.ru.md)

# China Travel Guide

An Agent Skill for Codex that gives international visitors actionable, official-source-first help for mainland China while refusing false certainty about dynamic or safety-critical facts.

> **Status and freshness:** This repository contains maintained guidance and policy snapshots, not guarantees. Immigration, payments, transport, opening hours, medical information, emergency contacts, and booking rules can change; confirm travel-critical details with a current official source before acting.

## Why this Skill

Travel questions often need an answer that is both useful now and honest about what still needs verification. This Skill turns a visitor's situation into practical next steps, names the conditions that could change the outcome, and points to the appropriate official authority instead of presenting stale information as certain.

## What it covers

| Area | What the Skill does | Built-in guardrail |
| --- | --- | --- |
| Visa and entry | Assesses possible entry routes from passport, purpose, dates, route, ports, and onward travel. | Uses **Eligibility undetermined** when required facts are missing; immigration makes the final admission decision. |
| Payments | Helps set up and troubleshoot mobile payments, international cards, cash, and bank-card alternatives. | Checks live official sources before quoting changing limits, fees, or supported cards. |
| Rail and local transport | Explains 12306 travel, station details, and local-transport planning. | Treats schedules, fares, booking rules, and station procedures as live information. |
| Translation | Translates visible travel text and helps make practical communication cards. | Marks ambiguous text rather than guessing, and does not promise allergy safety without confirmation. |
| Medicine-packaging translation | Translates legible labels, ingredients, directions, warnings, and approval details. | Gives no personalized medicine dosage, interaction assessment, or safety clearance. |
| Emergencies | Prioritizes immediate safety actions and stable nationwide emergency guidance. | Does not guarantee an English-speaking operator; suggests a safe interpretation fallback. |
| Foreign-traveler consular help | Directs travelers to their own embassy or consulate after incidents such as a lost passport. | Requires embassy contact verification from the traveler's government's current official page. |
| Itineraries | Builds realistic route suggestions with timing, booking checks, and alternatives. | Verifies live operator requirements and includes fallbacks for closures, delays, or sell-outs. |

## Quick start

The easiest installation path is the open Agent Skills installer:

```bash
npx skills add plaxkk/china-travel-guide --skill china-travel-guide -g -a codex -y
```

With `npx skills`, omit `-g` to install into the current project's agent-specific skill directory instead of your global Codex skills directory.

For a dependency-free manual Codex installation:

```bash
git clone https://github.com/plaxkk/china-travel-guide.git
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -R china-travel-guide/skills/china-travel-guide "${CODEX_HOME:-$HOME/.codex}/skills"
```

To update an installer-managed copy:

```bash
npx skills update -g china-travel-guide
```

For a manual installation, pull the repository again and copy the Skill directory again.

## Try it

Use these prompts in Codex:

```text
Use $china-travel-guide to check whether my passport, route, dates, and purpose may qualify for visa-free entry to mainland China.
Use $china-travel-guide to diagnose why my international card is failing in Alipay and give me practical backups.
Use $china-travel-guide to plan a five-day Beijing trip and verify live booking requirements from official sources.
Use $china-travel-guide to help after my passport was stolen in Shanghai. Give emergency actions first.
```

## How it works

The Skill starts with [`SKILL.md`](skills/china-travel-guide/SKILL.md) and progressively loads the resources relevant to the question: maintained policy and travel data in [`data/`](skills/china-travel-guide/data/), the official-source registry in [`references/`](skills/china-travel-guide/references/), validation helpers in [`scripts/`](skills/china-travel-guide/scripts/), and behavior and unit tests in [`tests/`](skills/china-travel-guide/tests/).

The repository is packaged as a skill-only Codex plugin through [`.codex-plugin/plugin.json`](.codex-plugin/plugin.json); the manifest exposes the Skill collection at `./skills/`.

For dynamic operational questions, it begins with the [official source registry](skills/china-travel-guide/references/official-sources.md), then checks the relevant authority's current page. The response separates confirmed facts, conditional conclusions, and missing information.

## Safety and trust model

- Treat live official confirmation as authoritative when it conflicts with a bundled snapshot, and report the mismatch.
- Keep admission, safety, money, and same-day travel guidance conditional until the necessary facts and current sources support it.
- For immediate threats to life or safety, give emergency action first; do not delay it for research or itinerary detail.
- Translate medicine packaging only when text is visible and legible. A licensed pharmacist or clinician must handle personal dosage, drug interactions, and suitability.
- For consular support, use the traveler's own government's official mission page. Do not treat China's 12308 service as foreign-traveler consular protection.

## Repository structure

```text
.codex-plugin/
└── plugin.json                     # Codex plugin manifest
skills/
└── china-travel-guide/
    ├── SKILL.md                    # Runtime instructions and resource routing
    ├── agents/openai.yaml          # Codex-facing Skill metadata
    ├── data/                       # Maintained policy, emergency, phrase, and route snapshots
    ├── references/                 # Official-source registry
    ├── scripts/                    # Skill validators
    └── tests/                      # Behavior-case inventory and Skill unit tests
tests/
└── test_plugin_layout.py           # Repository packaging integration test
```

## Validation

Run these checks from the repository root. The first two commands use local Codex system-skill paths, which may differ by environment.

```bash
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/plugin-creator/scripts/validate_plugin.py" .
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" skills/china-travel-guide
python3 skills/china-travel-guide/scripts/validate_skill.py
python3 skills/china-travel-guide/scripts/validate_visa_policies.py
python3 -m unittest discover -s skills/china-travel-guide/tests -v
python3 -m unittest discover -s tests -v
```

Based on the checked-in artifacts, the repository currently contains 18 behavior cases and 9 unit tests across the Skill and repository packaging checks. These are inventory counts, not a coverage claim.

## Data freshness

Policy maintainers should use the [official source registry](skills/china-travel-guide/references/official-sources.md) as the starting point for updates. For every travel-critical change, update the source URL, source date, and check date, then confirm the current official page still supports the guidance.

## Contributing

Contributions should preserve the distinction between maintained snapshots and live official confirmation. When changing travel-critical guidance, include the source URL, source date, and check date; update the relevant data or reference files; and run all validators in the [Validation](#validation) section before opening a change. `README.md` is the canonical edition: every README change must update all four language editions in the same pull request.

## Disclaimer

This repository is independent and is not affiliated with government agencies, OpenAI, transport operators, embassies, or medical providers. It is not a substitute for immigration authorities, legal counsel, clinicians, pharmacists, emergency responders, or consular officers.

## License

No open-source license is currently included. All rights are reserved unless the repository owner adds a license.
