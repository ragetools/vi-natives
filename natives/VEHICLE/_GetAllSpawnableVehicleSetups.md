---
ns: VEHICLE
aliases: ["_GET_ALL_SPAWNABLE_VEHICLE_ITEMS"]
confidence: rage.tools estimate low
---
## _GET_ALL_SPAWNABLE_VEHICLE_SETUPS

```c
// 0xFDD11D31045E5532
void _GET_ALL_SPAWNABLE_VEHICLE_SETUPS(Any* p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A81B40",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_GET_ALL_SPAWNABLE_VEHICLE_SETUPS",
 "estimate_confidence": "low",
 "estimate_evidence": "Walks the vehicle setup list DAT_14a4b9c30 (the one 0x0BD6/0x0C99 apply from) and fills a script int array with each entry's id (+0x10), keeping entries that pass (or with p1, fail) the check shared with _RELOAD_PED_WEAPON_BY_GUID."
}
```
