---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _SET_VEHICLE_ALARM_TIME

```c
// 0x10F7701F2CDFDC59
void _SET_VEHICLE_ALARM_TIME(Vehicle p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A91B40",
 "calls": 22,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vehicle, ms) -> vehicle settings component 144ec34b0: int slot 0 of +0x30 (1451245a0 XCHG [+0x18]) when that slot exists, -1 mapped to -2; SET_VEHICLE_ALARM writes flag index 0 of the same component through 144ec35b0 (SET_VEHICLE_HAS_MUTED_SIRENS uses index 0x23); values 0/-1/30000/1000 in carthieffail, vehicletip; sorts just before SET_VEHICLE_ALARM ('_' below the end of a name)",
 "scripthook_vi_guess": "SET_VEHICLE_ACTIVE_FOR_PED_NAVIGATION",
 "scripthook_vi_confidence": "inferred-medium"
}
```
