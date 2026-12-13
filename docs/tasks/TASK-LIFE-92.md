# LIFE-92

## Objective
Show official domains for Videochamada, Hextrue and Certevera on the products page

## Scope
Implement the stated objective in this repository; preserve unrelated behavior.

## Definition of done
All three domains are visible clickable links on desktop and mobile in production

## Decisions and findings
Use one portfolio list for all six links. Videochamada and Hextrue returned HTTP 200. Preserve full-row navigation. Added Certevera per follow-up based on certevera.com.

## Readers of changed state
None.

## Implementation and verification
Render the same domain used in href below each heading. TypeScript and build passed. SHIP review. Playwright verified all five labels and destinations at 390 and 1440 px, 6.53:1 contrast. See ~/artifacts/LIFE-92/pre*.png.

## Delivery and next steps
Pushed a73b267. Woodpecker pipeline 10 pending. Verify version.json and live screenshots after publication.

## Memory
agent:20261213154048774079
