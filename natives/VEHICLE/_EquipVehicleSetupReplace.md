---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _EQUIP_VEHICLE_SETUP_REPLACE

```c
// 0x0C9944B00BBAAA5B
BOOL _EQUIP_VEHICLE_SETUP_REPLACE(Entity p0, int p1, int p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04A81510",
 "calls": 5,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "VEHICLE::_EQUIP_VEHICLE_SETUP_REPLACE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, int, int setup, bool) -> bool: as 0x0BD6 with mode 1 passed to 1424ef550, the setup released by 1432e87b0 even when the vehicle is missing; mechanicintro and vehicle spawners call it with the setup hash; must sort between 0x0BD6 and EXPLODE_PROJECTILES"
}
```
