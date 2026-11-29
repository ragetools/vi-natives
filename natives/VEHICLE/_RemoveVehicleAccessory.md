---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _REMOVE_VEHICLE_ACCESSORY

```c
// 0xBAF45734DD937C4E
void _REMOVE_VEHICLE_ACCESSORY(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8CF40",
 "calls": 110,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_REMOVE_VEHICLE_ACCESSORY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, hash) FUN_144aa5360 -> FUN_143d1e200 on component 0x1E: finds the hash in definition table DAT_14ab83eb8 (needs +0x19==1), appends it once to the component list param_1[0x52] (sub-items of type 0/5 too) and calls vfunc +0x20 to rebuild; a removal list fits the REMOVE_ position; the noun is a guess"
}
```
