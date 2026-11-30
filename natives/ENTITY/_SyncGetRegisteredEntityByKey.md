---
ns: ENTITY
aliases: ["_SYNC_GET_RECORD"]
confidence: rage.tools estimate low
---
## _SYNC_GET_REGISTERED_ENTITY_BY_KEY

```c
// 0x6831EE4F62630BBA
BOOL _SYNC_GET_REGISTERED_ENTITY_BY_KEY(Any* p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044657A0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_SYNC_GET_REGISTERED_ENTITY_BY_KEY",
 "estimate_confidence": "low",
 "estimate_evidence": "1420f3050: builds a lookup key from the 8-byte value, finds it in the entity registry map 147bd7930 (14101c480) and writes the entity ref via 1402a6520(.., 2); returns found. Same registry as 0x6E17; caller clears out on failure."
}
```
