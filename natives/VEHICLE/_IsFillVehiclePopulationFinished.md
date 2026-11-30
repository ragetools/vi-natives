---
ns: VEHICLE
confidence: rage.tools exe-ghidra-medium
---
## _IS_FILL_VEHICLE_POPULATION_FINISHED

```c
// 0x3E044C412BDF60C5
BOOL _IS_FILL_VEHICLE_POPULATION_FINISHED();
```

## Return value

## Research
```json
{
 "rva": "0x04A88DC0",
 "calls": 4,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() state DAT_14a922e74 == 0 (2/3 while a fill runs, 60 s limit); story000 waits on it beside IS_INSTANTLY_FILL_PED_POPULATION_FINISHED",
 "estimate": "VEHICLE::_IS_FILL_VEHICLE_POPULATION_FINISHED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: state DAT_14a922e74 == 0 (set to 2/3 while a fill runs, with a 60 s limit, 0 when done); story000 waits on it beside IS_INSTANTLY_FILL_PED_POPULATION_FINISHED; HAS_INSTANT_FILL_VEHICLE_POPULATION_FINISHED reads another flag (DAT_14a4b9c20); IS_ENTRY_POINT_FOR_SEAT_CLEAR < it < IS_FLASH_LIGHT_ON"
}
```
