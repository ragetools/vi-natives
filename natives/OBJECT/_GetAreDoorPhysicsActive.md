---
ns: OBJECT
confidence: rage.tools estimate low
---
## _GET_ARE_DOOR_PHYSICS_ACTIVE

```c
// 0xCFE5547D536660B1
BOOL _GET_ARE_DOOR_PHYSICS_ACTIVE(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD09F0",
 "calls": 30,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "OBJECT::_GET_ARE_DOOR_PHYSICS_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (door id 64-bit) -> bool: FUN_143ce3230 = door record (FUN_140686700) byte +0x37 (after flags dword +0x34); scripts test it right after _SET_DOOR_OPEN_RATIO(door, -1.0, 1, 0) before setting door flag structs; must sort before GET_CAM_COORD so it cannot take the GET_DOOR_ vocabulary; meaning of +0x37 unresolved"
}
```
