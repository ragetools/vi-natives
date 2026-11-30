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
 "estimate_evidence": "Dynamic entity, no slot: FUN_142fabbf0(entity, hash, 0, BOOL) on component 0x22 (created when missing); scripts pass Hash(\"pickup_generic\") and other hashes with 1 before TASK_CARRIABLE and interaction events."
}
```
