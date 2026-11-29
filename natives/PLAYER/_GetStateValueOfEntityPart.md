---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_STATE_VALUE_OF_ENTITY_PART

```c
// 0x3667B44F0B027E92
float _GET_STATE_VALUE_OF_ENTITY_PART(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04501ED0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_STATE_VALUE_OF_ENTITY_PART",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, bone index) -> float: FUN_144516410 resolves the entity (FUN_140350170), FUN_14450d4a0 accepts types 2-4 and the index, FUN_144e25fc0 gets the fragment part (FUN_144e25680: frag inst, part < count) and returns a float of it; called after GET_ENTITY_BONE_INDEX_BY_NAME; squeezed between the spot-light getters and GET_STORY_"
}
```
