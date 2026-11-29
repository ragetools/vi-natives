---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_MOD_ITEM_COMPATIBILITY

```c
// 0x59D18972BBE09530
BOOL _GET_MOD_ITEM_COMPATIBILITY(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A843D0",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_MOD_ITEM_COMPATIBILITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: true bracket GET_MAX_AMMO..GET_NUM_AVAILABLE_VEHICLE_SEATS (GET_VEHICLE_MAX_NUMBER_OF_PASSENGERS at 0x4a84370 breaks order); item key looked up in item table DAT_14ab83eb8 (+0x20 key, +0x19 loaded), collects (type,value) pairs into a script array; scripts switch on type 0..5 and test the values against other items (compatibility/requirements); the word MOD is a guess"
}
```
