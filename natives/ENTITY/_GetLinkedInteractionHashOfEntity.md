---
ns: ENTITY
aliases: ["_GET_LINKED_ITEM_HASH_OF_ENTITY"]
confidence: rage.tools estimate low
---
## _GET_LINKED_INTERACTION_HASH_OF_ENTITY

```c
// 0x3BFBC0CDD9318DB2
int _GET_LINKED_INTERACTION_HASH_OF_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0B790",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_LINKED_INTERACTION_HASH_OF_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "Entity -> world-item/interaction component (shared with _GET_ENTITY_ITEM_USE_COUNT, _GET_ENTITY_INTERACTION_ENABLED) int +0x208; the only caller returns unless it equals Hash(\"vault\")."
}
```
