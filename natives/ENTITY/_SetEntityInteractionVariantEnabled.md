---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_INTERACTION_VARIANT_ENABLED

```c
// 0xF96D675C5F6AC723
void _SET_ENTITY_INTERACTION_VARIANT_ENABLED(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C14310",
 "calls": 77,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_INTERACTION_VARIANT_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (dynamic entity, hash, BOOL), no slot: FUN_142fabbf0(entity, hash, 0, BOOL) on component 0x22 (created when missing); hashes 0x68C28934, 0x95809EC5, 0x03357525; last of the family before SET_ENTITY_INVINCIBLE so it must sort after _TYPE"
}
```
