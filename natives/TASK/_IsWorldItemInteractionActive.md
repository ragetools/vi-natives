---
ns: TASK
confidence: rage.tools estimate low
---
## _IS_WORLD_ITEM_INTERACTION_ACTIVE

```c
// 0xEBAC5302B9E1929D
BOOL _IS_WORLD_ITEM_INTERACTION_ACTIVE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C0F60",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_IS_WORLD_ITEM_INTERACTION_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f38f0(ped) -> FUN_1424b9d20: ped item interaction FUN_144f3e9a0 exists and FUN_140dcee40(ped,0) record has flag 0x40 at +6; called on the player"
}
```
