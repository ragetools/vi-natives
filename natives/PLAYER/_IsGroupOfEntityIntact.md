---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_GROUP_OF_ENTITY_INTACT

```c
// 0xC7AE675388554FF1
BOOL _IS_GROUP_OF_ENTITY_INTACT(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04502CD0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_GROUP_OF_ENTITY_INTACT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, bone index) -> bool: FUN_144515bd0 -> FUN_144e25430: true when the fragment part exists (FUN_144e25490) and FUN_144e25570 is false; sibling of 0x6289"
}
```
