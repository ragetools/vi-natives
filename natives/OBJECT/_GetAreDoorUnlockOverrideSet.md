---
ns: OBJECT
aliases: ["_GET_ARE_DOOR_FLAG_SET"]
confidence: rage.tools estimate low
---
## _GET_ARE_DOOR_UNLOCK_OVERRIDE_SET

```c
// 0x5ABD65B978E27958
BOOL _GET_ARE_DOOR_UNLOCK_OVERRIDE_SET(Any p0);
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
 "estimate": "OBJECT::_GET_ARE_DOOR_UNLOCK_OVERRIDE_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "Door record (FUN_140686700) bit 7 of byte +0x36; shared.cs treats a locked door as usable when this or 0xFB6559CAAF4BB56B is set. Renamed to sort after _GET_ARE_DOOR_PHYSICS_ACTIVE."
}
```
