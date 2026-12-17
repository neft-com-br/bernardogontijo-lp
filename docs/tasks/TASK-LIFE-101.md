# LIFE-101

## Objective
Make each CDL prompt interview the participant rather than prescribe a worked example. Teach Google Drive setup and record management. Place the supplied audio and approval sequence immediately after slide 13 and before the four Cs.

## Scope
Publish only the standalone participant guide and its ZIP under /cdl/. The slides are a separate document for the presenter. The static guide collects no data. Participants use their own training folder and agent connector.

## Definition of done
Open the guide and deep links via HTTPS without authentication. Read and copy each prompt on mobile. The downloadable folder must match the guide, contain reusable templates and distinguish proposed rules from approved ones. Use one read-only Google Drive check, a directory and file policy, a manual fallback, blank models and six reusable interview prompts with no seeded workflow or approvals. Check the process handoff. Keep the recording out of the public kit and support offline presentation playback. Verify PDF and HTML QR codes against the deployed guide.

## Decisions and findings
Use a single participant-defined workflow throughout. Separate prompts from blank templates. Require explicit source, review and exceptions. Retain anchor names and kit URL. The slide deck is delivered privately on the board.

## Readers of changed state
The ZIP builder reads the access rules, six blank models and seven prompts. Slide anchors are stable. Regenerate the kit and verify its contents against the rendered page.

## Implementation and verification
Check build, guide, six prompts, public archive, QR codes, offline playback and private PDF fallback.

## Delivery and next steps
Verify the public version and private presentation downloads.

## Memory
Mobile access requires a direct PDF fallback.
