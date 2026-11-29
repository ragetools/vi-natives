---
ns: ENTITY
confidence: rage.tools estimate low
---
## _BLOCK_ENTITY_DESPAWN

```c
// 0x6B50ABCAE5A23505
void _BLOCK_ENTITY_DESPAWN(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BC6DC0",
 "calls": 32,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_BLOCK_ENTITY_DESPAWN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, bool) -> FUN_140ae2200(entity, !bool): per entity type flags (object +0x20 bit 52, ped component FUN_144fa1860 +0xe40 bit 8, others +0x180 bit 5) and add/remove in list DAT_14a9e9058 (FUN_1424d1720/1790); scripts pass 1 on compound gang peds; after _ATTACH_VOLUME_TO_ENTITY; meaning guessed"
}
```
