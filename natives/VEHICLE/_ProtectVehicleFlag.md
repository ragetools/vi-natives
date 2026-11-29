---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _PROTECT_VEHICLE_FLAG

```c
// 0x3D56226E656A4724
void _PROTECT_VEHICLE_FLAG(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8C770",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_PROTECT_VEHICLE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> archetype+0x5c type checks 144fc6490/144fc64b0, component 1406ca280 +0x298 bit 3 = bool; set to 1 with SET_VEHICLE_STRONG and SET_VEHICLE_IS_CONSIDERED_BY_PLAYER(0); bit meaning unknown"
}
```
