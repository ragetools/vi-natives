---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SYNC_GET_DATA_AT_ENTITY_INDEX

```c
// 0x1C176B256983924E
BOOL _SYNC_GET_DATA_AT_ENTITY_INDEX(Entity p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04465490",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "ENTITY::_SYNC_GET_DATA_AT_ENTITY_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "(entity, index, &vector) -> bool: ResolveEntityRef, component 145162130(+0x9c), list +0x30 count +0x2c, element +0xe0 -> 16 bytes at +0x20 copied out; gamemodes loops index 0..4 until false"
}
```
