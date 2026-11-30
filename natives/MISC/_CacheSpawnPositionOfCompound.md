---
ns: MISC
aliases: ["_CACHE_COMPOUND_SPAWN_POSITION"]
confidence: rage.tools estimate low
---
## _CACHE_SPAWN_POSITION_OF_COMPOUND

```c
// 0x9F0DA767C013CCBF
void _CACHE_SPAWN_POSITION_OF_COMPOUND(int p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C05EE0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_CACHE_SPAWN_POSITION_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "(compound, Vector3): appends the 16-byte position to the growable list +0x68/+0x6c/+0x70 of the compound record. Scripts pass a tagged ped's GET_ENTITY_COORDS after _ADD_ENTITY_TAG."
}
```
