# LIFE-91

## Objective
Redesign bernardogontijo.com and refresh products

## Scope
Implement the stated objective in this repository; preserve unrelated behavior.

## Definition of done
Light responsive animated portfolio, crawlable HTML, no AI consulting offer, live desktop and mobile evidence

## Decisions and findings
Live home offered consulting. Both crawler files referenced another host. Keep the four active products and professional contact. Preserve unrelated legacy routes.

## Readers of changed state
src/components/Header.tsx:13 reads restored scroll position. src/pages/index.tsx links to profile sections. version.cjs exposes publisher SHA to OPS.

## Implementation and verification
Next build passed (21 pages). Static HTML checked. Contrast 6.53 to 16.71. TypeScript passed. Chromium 1440 and 390 passed anchor, keyboard, overflow and reduced motion checks. Evidence in ~/artifacts/LIFE-91/preview*.png.

## Delivery and next steps
Include a visible Hextrue reference and verify the link on the live page. Verify Woodpecker master publication via version.json (publisher host.py exports GIT_SHA).

## Memory
agent:20261212180152172480 — publisher and repository contract. Original checkout index and files matched historical tree 5943636. Re-enrolled both paths via prepare to record checkout migration. Original source files untouched.
