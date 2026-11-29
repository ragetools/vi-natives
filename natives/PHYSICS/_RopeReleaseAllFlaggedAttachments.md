---
ns: PHYSICS
confidence: rage.tools estimate low
---
## _ROPE_RELEASE_ALL_FLAGGED_ATTACHMENTS

```c
// 0x32B070CDF4841B3F
void _ROPE_RELEASE_ALL_FLAGGED_ATTACHMENTS();
```

## Research
```json
{
 "rva": "0x04461A30",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PHYSICS::_ROPE_RELEASE_ALL_FLAGGED_ATTACHMENTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): walks every rope in list DAT_149e44ec8 and calls 145e6dd30(rope, id +0xf0) for each attachment whose byte +0xdd has bit 6; called at an anim scene phase 0.41..0.7; meaning of the flag unknown; must sort between ROPE_IS_ and 0x1DB5"
}
```
