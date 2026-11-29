---
ns: VOLUME
confidence: rage.tools estimate low
---
## _REMOVE_VEHICLE_DRIVING_SETTINGS_FROM_VOLUME

```c
// 0x4AF6ED37F0E84EF1
BOOL _REMOVE_VEHICLE_DRIVING_SETTINGS_FROM_VOLUME(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8D1B0",
 "calls": 602,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "VOLUME::_REMOVE_VEHICLE_DRIVING_SETTINGS_FROM_VOLUME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (volume) -> bool: thunk_FUN_1457245d0 removes the last type-0xC2 extension when bit +0x6C&4 is set and refreshes the area (FUN_140f139d0); inverse of 0x4EFAAA8B; sorts REMOVE_VEHICLE_ASSET..REMOVE_VEHICLE_UPSIDEDOWN_CHECK; what 0xC2 configures is unknown"
}
```
