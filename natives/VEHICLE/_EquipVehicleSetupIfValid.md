---
ns: VEHICLE
aliases: ["_EQUIP_VEHICLE_SETUP_REPLACE"]
confidence: rage.tools estimate low
---
## _EQUIP_VEHICLE_SETUP_IF_VALID

```c
// 0x0C9944B00BBAAA5B
BOOL _EQUIP_VEHICLE_SETUP_IF_VALID(Vehicle p0, int p1, int p2, int p3);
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
 "estimate": "VEHICLE::_EQUIP_VEHICLE_SETUP_IF_VALID",
 "estimate_confidence": "low",
 "estimate_evidence": "As 0x0BD6 but applies the setup only when its entry passes the check shared with _RELOAD_PED_WEAPON_BY_GUID and returns that result; releases the baked setup even when the vehicle is missing; vehicle spawners call it after 0x6641A3E95C5A9BCF."
}
```
