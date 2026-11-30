---
ns: ENTITY
aliases: ["_GET_IS_ITEM_GUID_ACTIVE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_IS_TRACKED_ENTITY_ACTIVE

```c
// 0x4EF42D5028285F5F
BOOL _GET_IS_TRACKED_ENTITY_ACTIVE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83960",
 "calls": 75,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "2-cell reference key looked up in a 0x110-stride hash table (same helper as _IS_VALID_GUID); returns whether present. 75 call sites, polled in mission state machines and fed a Guid. | third blind reading agrees: _GET_IS_ENTITY_ACTIVE"
}
```
