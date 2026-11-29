---
ns: PERSCHAR
confidence: rage.tools estimate medium
---
## _FORCE_DESPAWN_PERSCHAR

```c
// 0x093C2D7884DFB077
void _FORCE_DESPAWN_PERSCHAR(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC9DC0",
 "calls": 657,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_FORCE_DESPAWN_PERSCHAR",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among ENABLE_CONTROL_ACTION < ENABLE_PERSISTENT_CHARACTER < FAKE_SET_PED_LOCO_INJURED < FIND_ALL_ATTACHED_CARRIABLE_ENTITIES < FORCE_DESPAWN_PERSCHAR < FORCE_ALL_HEADING_VALUES_TO_ALIGN < FORCE_INSTANT_LEG_IK_SETUP < FORCE_PED_AI_AND_ANIMATION_UPDATE < FORCE_PED_DEATH; "
}
```
