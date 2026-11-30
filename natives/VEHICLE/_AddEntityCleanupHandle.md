---
ns: VEHICLE
aliases: ["_ACTIVATE_VEHICLE_HANDLE_STUB"]
confidence: rage.tools estimate low
---
## _ADD_ENTITY_CLEANUP_HANDLE

```c
// 0x8800EF23D36DDD49
void _ADD_ENTITY_CLEANUP_HANDLE(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A7E270",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "VEHICLE::_ADD_ENTITY_CLEANUP_HANDLE",
 "estimate_confidence": "low",
 "estimate_evidence": "empty stub: takes the script lock and returns; gamemodes calls it next to 0xE375 on two handles of an object being torn down; name only placed by position"
}
```
