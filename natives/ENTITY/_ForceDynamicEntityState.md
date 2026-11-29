---
ns: ENTITY
confidence: rage.tools estimate low
---
## _FORCE_DYNAMIC_ENTITY_STATE

```c
// 0x3C83482294263CEA
void _FORCE_DYNAMIC_ENTITY_STATE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C13110",
 "calls": 143,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_FORCE_DYNAMIC_ENTITY_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CDynamicEntity, hash): gets or creates component type 0x33 (144c1cb30), sets dirty bit 8 at +0x298 and 140ac0a80 stores the hash at +0x238 overriding the archetype default; literals include 'empty' (0xBBD57BED); bracket DOES_PICKUP_OBJECT_EXIST..GET_CLOSEST_OBJECT_OF_TYPE fits FORCE_, noun invented"
}
```
