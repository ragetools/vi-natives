---
ns: PED
confidence: rage.tools estimate medium
---
## CLEAR_PED_LAST_DAMAGE_BONE

```c
// 0x67CE305FCA5A9DD2
void CLEAR_PED_LAST_DAMAGE_BONE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC8360",
 "calls": 120,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::CLEAR_PED_LAST_DAMAGE_BONE",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among CLEAR_PED_DECORATIONS < CLEAR_PED_DESIRED_LOCO_MOTION_TYPE < CLEAR_PED_ENV_DIRT < CLEAR_PED_MAX_MOVE_BLEND_RATIO < CLEAR_PED_LAST_DAMAGE_BONE < CLEAR_PED_TARGET_ACTION_DISABLE_FLAG < CLEAR_PED_WETNESS < CLEAR_RAGDOLL_BLOCKING_FLAGS < GET_CONTROL_HOW_LONG_AGO; "
}
```
