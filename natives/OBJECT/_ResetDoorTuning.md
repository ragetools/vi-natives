---
ns: OBJECT
aliases: ["_RESET_DOOR_STATE"]
confidence: rage.tools estimate low
---
## _RESET_DOOR_TUNING

```c
// 0x3B63083E829E8335
void _RESET_DOOR_TUNING(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD61C0",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "OBJECT::_RESET_DOOR_TUNING",
 "estimate_confidence": "low",
 "estimate_evidence": "Twin of 0xA2A6 on the other door table: default entry from table 0x147c22938 stored as index at +0x105, entity refreshed on change; scripts call it right after 0xA2A6 or on _GET_DOOR_FROM_HASH doors."
}
```
