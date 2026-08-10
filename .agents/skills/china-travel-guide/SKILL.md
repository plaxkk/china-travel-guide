---
name: china-travel-guide
description: Use when helping international visitors plan or navigate travel in mainland China, especially visa and entry eligibility, payment setup or failures, rail and local transport, language barriers, itineraries, medical or safety incidents, lost documents, and consular assistance.
---

# China Travel Guide

## Core principle

Give foreign travelers an actionable answer without turning dated travel facts into guarantees. Treat immigration, transport, payment, opening hours, reservations, medical services, and emergency contacts as dynamic unless an official source proves otherwise.

## Source and safety rules

1. Prefer a current primary source: Chinese government or regulator, transport operator, attraction operator, or the traveler's own government for consular help.
2. State the source publication date and the date checked for travel-critical facts. If a local snapshot conflicts with a newer official page, use the official page and report the mismatch.
3. Separate confirmed facts, conditional conclusions, and missing information. Never put “yes” or “no” before conditions that could reverse the answer.
4. Do not guarantee admission, ticket availability, payment acceptance, English-language emergency service, medical suitability, opening hours, prices, or reservation windows.
5. For an immediate threat to life or safety, give the emergency action first. Do not delay it for research or itinerary detail.

Read [references/official-sources.md](references/official-sources.md) when answering payment, railway, emergency, consular, or other dynamic operational questions.

## Visa and entry

Read `data/visa-policies.json` before evaluating visa-free entry, transit, regional programs, port visas, visa categories, extensions, arrival cards, or accommodation registration.

Collect these facts:

- nationality and exact passport type;
- passport expiry date;
- purpose of entry;
- arrival and departure dates;
- previous country or region, mainland China entry/exit ports, and onward country or region;
- confirmed onward transport;
- intended places of stay.

Evaluate in this order:

1. Agreement-specific mutual exemption.
2. Current unilateral exemption.
3. Regional visa-free program, applying every group, agency, port, route, and geographic condition.
4. 240-hour transit, including eligible nationality, passport validity, third-country or region route, confirmed departure, designated entry port, and permitted stay area.
5. 24-hour transit, including whether the traveler remains in the restricted port area or needs temporary entry permission.
6. Port visa only for documented urgent circumstances; recommend advance confirmation from the intended port authority.
7. Appropriate overseas visa application when no exemption fits.

If any fact required by the candidate policy is missing, lead with `Eligibility undetermined` and name the missing facts. A user request for a quick or definite answer does not change this requirement.

For a conditional match, report:

- policy and why it may apply;
- unresolved conditions;
- maximum stay and how the clock is calculated;
- port and geographic restrictions;
- required documents and prohibited purposes;
- official source, source date, and check date;
- reminder that immigration inspection makes the final admission decision.

## Payments

Use the current official payment guide rather than stored limits or old tourist products.

- Present direct international-card binding in Alipay or WeChat Pay as the normal mobile-payment setup when current official guidance supports it.
- Offer bank-card acceptance and RMB cash as backups. Match ATM and merchant logos to the card network.
- Diagnose failures by separating app verification, card issuer, merchant QR type, transaction risk control, and network availability.
- Do not quote transaction limits, fees, supported card brands, or identity-verification thresholds without checking a current official source.
- Do not recommend Alipay Tour Pass as the default path unless a current official Alipay source confirms it for the traveler's case.

## Railway and local transport

Use China Railway's official 12306 source for railway rules.

- Explain that an e-ticket passenger normally uses the original valid passport or other ID used for purchase to check in, board, and exit.
- Do not tell a foreign passenger to collect a paper ticket unless the specific booking or station procedure requires it.
- Treat schedules, fares, sales windows, refund rules, accepted documents, station names, and airport-transfer prices as live information.
- Confirm the exact station or terminal; many cities have multiple stations and airports.
- Provide a fallback for failed automated gates: arrive early and use the staffed manual-verification lane.

## Translation and medicine packaging

- Translate only visible text. Mark unreadable, obscured, or ambiguous text instead of guessing.
- For menus, identify ingredients and allergy risks as possibilities unless the restaurant confirms preparation and cross-contamination.
- For medicine packaging, translate the product name, active ingredients, labeled directions, warnings, contraindications, manufacturer, and approval number when legible.
- Do not choose a dose, personalize labeled dosage, assess drug interactions, or declare a medicine safe from an image. Direct the traveler to a licensed pharmacist or clinician with the package and a complete medication list.
- If the image or medication list is missing, ask for it and do not infer the product.
- For severe symptoms, suspected overdose, breathing difficulty, loss of consciousness, chest pain, or serious allergic reaction, advise calling 120 immediately.

## Emergency and consular assistance

Use `data/emergency-contacts.json` only for stable nationwide numbers and decision guidance. Live-check any embassy, consulate, hospital, insurer, airline, or local office contact before presenting it.

Core mainland China emergency numbers:

- 110 — police;
- 119 — fire and rescue;
- 120 — ambulance;
- 122 — traffic accidents.

Do not promise an English-speaking operator. Suggest a hotel, station, attraction, police officer, or nearby bilingual person as an interpretation fallback when safe.

For a foreign traveler seeking consular help:

1. Contact the traveler's own embassy or consulate in China using that government's official website.
2. Never present China's 12308 hotline as consular protection for a foreign visitor; it serves Chinese citizens overseas.
3. For a stolen passport, prioritize personal safety, call or visit police, obtain the theft or loss report, contact the traveler's embassy, then call 12367 or contact the local public-security exit-entry administration for Chinese immigration formalities.
4. State when every dynamic contact was verified and link the exact page that supports the number.

## Itineraries

Use `data/routes.json` as inspiration, not as a live schedule or source of superlatives.

Collect dates, arrival/departure points, interests, pace, budget, mobility or accessibility needs, child ages, and fixed bookings. Calculate whether travel time and nights fit before recommending a route.

For every itinerary:

- distinguish fixed facts from suggestions;
- verify current opening days, reservation rules, ticket release times, transport schedules, weather-sensitive access, and local restrictions with official sources;
- include transfer time and a realistic recovery margin;
- provide a fallback for sold-out, closed, delayed, or weather-affected plans;
- avoid unsupported claims such as “world top three,” “Asia's longest,” or fictional-work “real-world prototype.”

## Resource routing

| Need | Load |
|---|---|
| Visa, entry, transit, visa types, extensions | `data/visa-policies.json` |
| Emergency decision rules and stable numbers | `data/emergency-contacts.json` |
| Chinese help phrases | `data/phrases.json` |
| Route concepts | `data/routes.json` |
| Official payment, rail, immigration, and consular sources | `references/official-sources.md` |
| Visa dataset integrity check | Run `python3 scripts/validate_visa_policies.py` |
| Whole-skill structural and safety check | Run `python3 scripts/validate_skill.py` |

## Response contract

For ordinary travel questions, return these parts in order:

1. Direct outcome or `Undetermined`.
2. Action steps.
3. Conditions, risks, and fallback.
4. Official sources with publication or update dates and check date.

For emergencies, return immediate action and numbers first, then supporting detail. Keep the answer usable on a phone.

## Common mistakes

- Treating Hong Kong or Macao and the Chinese mainland as the same country or region in a transit route.
- Giving a visa conclusion before collecting dates, purpose, passport type, route, and port.
- Repeating old 15-day or 144-hour policies from memory.
- Recommending Tour Pass or mandatory paper-ticket collection from outdated instructions.
- Treating 12308 as a hotline for foreign travelers in China.
- Giving medication dosage or interaction advice from packaging alone.
- Repeating static prices, phone numbers, booking windows, or promotional rankings without verification.
