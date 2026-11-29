---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _APPLY_VEHICLE_DATA_PRESET

```c
// 0x6641A3E95C5A9BCF
void _APPLY_VEHICLE_DATA_PRESET(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A7E950",
 "calls": 35,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_APPLY_VEHICLE_DATA_PRESET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle CVehicle, hash) -> FUN_144abd8e0 -> FUN_143815be0(veh, 0, hash, 0), which reads the same table DAT_14ab83ec0 as 0xF8D9 and vehicle component 0x1E; hashes 0x3B7F2B61, 0x80297F1D, 0x99A7C190 unresolved; sorts ADD_VEHICLE_UPSIDEDOWN_CHECK..ARE_ALL_VEHICLE_WINDOWS_INTACT, where APPLY_ fits"
}
```
