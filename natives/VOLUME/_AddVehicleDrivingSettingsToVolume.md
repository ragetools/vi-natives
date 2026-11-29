---
ns: VOLUME
confidence: rage.tools estimate low
---
## _ADD_VEHICLE_DRIVING_SETTINGS_TO_VOLUME

```c
// 0x4EFAAA8B00E43911
BOOL _ADD_VEHICLE_DRIVING_SETTINGS_TO_VOLUME(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A7E5A0",
 "calls": 408,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VOLUME::_ADD_VEHICLE_DRIVING_SETTINGS_TO_VOLUME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (volume, struct*) -> bool: thunk_FUN_145724670 adds or updates the type-0xC2 extension (ctor FUN_145724760: 100,100,100,2000, flags 0x10001, 10000,10000) on the area of map DAT_14ab5d230 that shipped _SET_ALL_VEHICLE_GENERATORS_ACTIVE_IN_VOLUME also uses; renamed to pair with 0x4AF6ED37 (remove) and sorts _ADD_BOUNDS_TO_AGGREGATE_VOLUME..ARE_ALL_VEHICLE_WINDOWS_INTACT; what 0xC2 co"
}
```
