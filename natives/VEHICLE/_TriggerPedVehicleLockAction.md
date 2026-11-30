---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _TRIGGER_PED_VEHICLE_LOCK_ACTION

```c
// 0x45CA593B91381B6F
void _TRIGGER_PED_VEHICLE_LOCK_ACTION(Entity p0, Entity p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A96400",
 "calls": 6,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "VEHICLE::_TRIGGER_PED_VEHICLE_LOCK_ACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "Builds item-interaction event 0x15 for the ped about the vehicle (hash 0x9482432E or 0xC733EAAE by bool) and sets ped flag 0x20000000/0x8000; scripts call it then SET_VEHICLE_DOORS_LOCKED, alternative to the needs-keys native."
}
```
