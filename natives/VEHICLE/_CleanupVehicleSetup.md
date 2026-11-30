---
ns: VEHICLE
aliases: ["_CLEAR_ACTIVE_FLAG_FOR_ID"]
confidence: rage.tools estimate low
---
## _CLEANUP_VEHICLE_SETUP

```c
// 0xCB47A028930DA6E8
void _CLEANUP_VEHICLE_SETUP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A7F810",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "VEHICLE::_CLEANUP_VEHICLE_SETUP",
 "estimate_confidence": "low",
 "estimate_evidence": "144abbc20 walks the global array DAT_14a4a03c8 (count 14a4a03c4, stride 0x10) and clears byte +8 of every entry whose object +0x20 equals id; story script passes a stored id then sets it to -1."
}
```
