---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_IS_CARRYING_ENTITY

```c
// 0xDBA0C219686F9FE8
BOOL _GET_IS_CARRYING_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0B190",
 "calls": 176,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_IS_CARRYING_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "Dynamic entity -> carry component (shared with _HAS_ENTITY_TAG/GET_CARRIABLE_FROM_ENTITY) byte +0x134. Scripts call it on PLAYER_PED_ID after hiding weapons and break when false; on true they build an itemset of carried things."
}
```
