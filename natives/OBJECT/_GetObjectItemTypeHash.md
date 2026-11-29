---
ns: OBJECT
confidence: rage.tools estimate low
---
## _GET_OBJECT_ITEM_TYPE_HASH

```c
// 0x24F3F576C9731D15
int _GET_OBJECT_ITEM_TYPE_HASH(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C138E0",
 "calls": 14,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "OBJECT::_GET_OBJECT_ITEM_TYPE_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: pointer to an object handle -> 14133bbd0 -> object component 9 (14523b630, entity type 4) +0x10 int; callers compare it with the hash 0xF8B73437; between GET_OBJECT_FRAGMENT_DAMAGE_HEALTH and GET_OBJECT_TINT_INDEX; what the hash classifies is not identified"
}
```
