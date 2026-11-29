---
ns: OBJECT
confidence: rage.tools estimate low
---
## _GET_DOOR_ENTITY_GROUP

```c
// 0xC4502554656C40E2
int _GET_DOOR_ENTITY_GROUP(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD19D0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "OBJECT::_GET_DOOR_ENTITY_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (door id) -> int: FUN_1417ca600 door record, byte +0x105 used as index into door table 0x147c22950/58 (142c15f80); bracket _GET_DOOR_ENTITY_FLAG.._GET_DOOR_FROM_ENTITY; meaning of the table a guess"
}
```
