---
ns: VOLUME
confidence: rage.tools exe-ghidra-medium
---
## _REMOVE_VEHICLE_DRIVING_SETTINGS_FROM_VOLUME

```c
// 0x4AF6ED37F0E84EF1
BOOL _REMOVE_VEHICLE_DRIVING_SETTINGS_FROM_VOLUME(int area);
```

## Parameters
* **area**:

## Return value

## Research
```json
{
 "rva": "0x04A8D1B0",
 "calls": 602,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(area) -> bool: finds the script area, removes its last type-0xC2 extension when flag +0x6C&4 is set and refreshes it; 0xC2 is the extension _ADD_VEHICLE_DRIVING_SETTINGS_TO_VOLUME adds; 602 cleanup calls with _TAG_GET_AREA",
 "estimate": "VOLUME::_REMOVE_VEHICLE_DRIVING_SETTINGS_FROM_VOLUME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (volume) -> bool: thunk_FUN_1457245d0 removes the last type-0xC2 extension when bit +0x6C&4 is set and refreshes the area (FUN_140f139d0); inverse of 0x4EFAAA8B; sorts REMOVE_VEHICLE_ASSET..REMOVE_VEHICLE_UPSIDEDOWN_CHECK; what 0xC2 configures is unknown"
}
```
