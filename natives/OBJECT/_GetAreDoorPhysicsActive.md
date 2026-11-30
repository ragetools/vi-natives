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
 "estimate_evidence": "Door record (FUN_140686700) byte +0x37; club scripts test it after _SET_DOOR_OPEN_RATIO(door,-1,1,0) before setting door flags 0x01000000."
}
```
