---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_VEHICLE_FITTED_ITEM_HASH

```c
// 0xC5FDA9F7CD48D9FF
int _GET_VEHICLE_FITTED_ITEM_HASH(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A86720",
 "calls": 49,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_FITTED_ITEM_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle -> component 0x1E item iterator (144e68240 over +0x304/+0x308) filtered to item type 0x39 (hash 0x13b0c109), returns the item's hash (+0x10); scripts compare it with 0x34C2AFDD / 0x98CA3457"
}
```
