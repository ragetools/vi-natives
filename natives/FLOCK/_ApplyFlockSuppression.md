---
ns: FLOCK
confidence: rage.tools estimate low
---
## _APPLY_FLOCK_SUPPRESSION

```c
// 0x36A2FD5E51462329
void _APPLY_FLOCK_SUPPRESSION(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C05770",
 "calls": 13,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "FLOCK::_APPLY_FLOCK_SUPPRESSION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): writes global byte DAT_14ab76778, read by FUN_140495a90, which skips a per-frame pass over list 0x14ab76268 when set; scripts toggle 0/1; bracket _ANIMPOSTFX_GET_STACKHASH..APPLY_FORCE_TO_ENTITY_CENTER_OF_MASS; the subsystem is a guess"
}
```
