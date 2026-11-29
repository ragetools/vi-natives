---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _ALLOW_PERSCHAR_TO_DESPAWN

```c
// 0x21705E64B07E152E
void _ALLOW_PERSCHAR_TO_DESPAWN(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC6840",
 "calls": 308,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_ALLOW_PERSCHAR_TO_DESPAWN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (perschar handle) -> FUN_1416c3fe0(node,1) (or FUN_1428553b0): sets +0x1A0, which drops the node's hold on its spawned ped (FUN_141102d60 clears the +0x1c8 reference); scripts call it on each valid perschar before releasing it (0x56F4 _RELEASE_PERSCHAR_OWNERSHIP); fits ALLOW_ in ADD_RELATIONSHIP_GROUP..APPLY_PED_DAMAGE_PACK; words guessed"
}
```
