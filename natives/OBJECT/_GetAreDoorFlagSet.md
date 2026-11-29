---
ns: OBJECT
confidence: rage.tools estimate low
---
## _GET_ARE_DOOR_FLAG_SET

```c
// 0x5ABD65B978E27958
BOOL _GET_ARE_DOOR_FLAG_SET(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD0A50",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "OBJECT::_GET_ARE_DOOR_FLAG_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (door id) -> bool: FUN_140686700 door record, returns bit 7 of byte +0x36 (bit 23 of flags dword +0x34, whose bit 0 is locked); scripts skip doors with it set together with 0xFB6559CAAF4BB56B; bracket _FORCE_GAMEPLAY_CAM_HEADING_LIMITS..GET_CAM_COORD leaves only GET_A*/GET_B*-style words"
}
```
