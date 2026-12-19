# LIFE-105

## Objective
Unpublish the CDL workshop from bernardogontijo.com

## Scope
Implement the stated objective in this repository; preserve unrelated behavior.

## Definition of done
CDL page and direct downloads unavailable, homepage still accessible

## Decisions and findings
Archive the entire static directory outside public to preserve the kit and prevent direct access. Biography mentions are unrelated.

## Readers of changed state
scripts/pack-cdl.py:7 now reads and writes the archive. No site links found.

## Implementation and verification
TypeScript and production build passed. out/cdl absent. Repacking preserved the ZIP byte for byte. Review SHIP.

## Delivery and next steps
Push master and verify the served revision and HTTP responses.

## Memory
agent:20261217181326893045 (previous kit location).
