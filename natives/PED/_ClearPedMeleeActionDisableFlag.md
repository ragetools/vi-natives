---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAR_PED_MELEE_ACTION_DISABLE_FLAG

```c
// 0x5117488EEC420EA9
void _CLEAR_PED_MELEE_ACTION_DISABLE_FLAG(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BC7F50",
 "calls": 363,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_PED_MELEE_ACTION_DISABLE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_141b2d7b0(ped,flag,0) clears a bit of component 0x2002a +0x610; flags share the enum of the +0x620 set whose clear is CLEAR_PED_TARGET_ACTION_DISABLE_FLAG, so the suffix ACTION_DISABLE_FLAG is likely; tighter bracket from shipped neighbours: clear after _CLEAR_PED_MAX_MOVE_BLEND_RATIO (high), setter 0x9342 after SET_PED_MAX_TIME_UNDERWATER and before SET_PED_MIN_MOVE_BLEND_RATI"
}
```
