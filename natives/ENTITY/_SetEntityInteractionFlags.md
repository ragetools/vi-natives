---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_INTERACTION_FLAGS

```c
// 0xD2E2C85DC0E3A3EA
void _SET_ENTITY_INTERACTION_FLAGS(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C13F90",
 "calls": 368,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_INTERACTION_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: unchanged: (Entity, 60-bit mask, BOOL) -> FUN_141430390 per set bit: component 0x22 +0x120 bitset (bit 13 also touches component 0x21); the same bitset is replayed by deferred command FUN_142080e20 for entity types 2..4; nothing names the bitset"
}
```
