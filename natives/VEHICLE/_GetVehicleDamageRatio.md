---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_VEHICLE_DAMAGE_RATIO

```c
// 0xC26C7E69CF94CBB1
float _GET_VEHICLE_DAMAGE_RATIO(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x02B78D50",
 "calls": 133,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_DAMAGE_RATIO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: vehicle -> float +0x70 of FUN_144db7b80's component (siblings C2A9 +0x6c, B682 +0x68); in VI GET_VEHICLE_ENGINE/PETROL_TANK_HEALTH read 1-FUN_141733d90(part hash) and BODY_HEALTH another path, so this float is none of those; scripts treat >= 1.0 / >= 0.5 as wrecked beside !IS_VEHICLE_DRIVEABLE; block 0x2b78 has only two weak anchors, no bracket; not settled"
}
```
