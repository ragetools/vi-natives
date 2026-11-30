---
ns: PERSCHAR
aliases: ["_FORCE_DESPAWN_PERSCHAR"]
confidence: rage.tools exe-ghidra-medium
---
## _FLAG_PERSCHAR_FOR_DESPAWN

```c
// 0x093C2D7884DFB077
void _FLAG_PERSCHAR_FOR_DESPAWN(Entity p0);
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
 "evidence": "perschar record: despawns each group member, releases ped/vehicle handles +0x38/+0x40, sets despawn byte +0x1a0 recursively; scripts (657 calls, guide name FORCE_DESPAWN_PERSCHAR) call it before _DISABLE_PERSISTENT_CHARACTER; name kept in window",
 "estimate": "PERSCHAR::_FORCE_DESPAWN_PERSCHAR",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among ENABLE_CONTROL_ACTION < ENABLE_PERSISTENT_CHARACTER < FAKE_SET_PED_LOCO_INJURED < FIND_ALL_ATTACHED_CARRIABLE_ENTITIES < FORCE_DESPAWN_PERSCHAR < FORCE_ALL_HEADING_VALUES_TO_ALIGN < FORCE_INSTANT_LEG_IK_SETUP < FORCE_PED_AI_AND_ANIMATION_UPDATE < FORCE_PED_DEATH; "
}
```
