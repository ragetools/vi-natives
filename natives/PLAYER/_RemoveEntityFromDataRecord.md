---
ns: PLAYER
confidence: rage.tools estimate low
---
## _REMOVE_ENTITY_FROM_DATA_RECORD

```c
// 0xEA6D46237CA963C7
BOOL _REMOVE_ENTITY_FROM_DATA_RECORD(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04505600",
 "calls": 32,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PLAYER::_REMOVE_ENTITY_FROM_DATA_RECORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, record id) -> bool: thunk_FUN_14282cc30 binary-searches DAT_149e44d98 (lock DAT_1478afb28) for the id, FUN_141d06110 takes the entity out of the record's list, returns whether its model matches the record's hash for its class (ped vs other), and when both counts reach 0 calls FUN_14199eac0(id); the records 0x0E60 creates; between 0x9CDD and 0x1902"
}
```
