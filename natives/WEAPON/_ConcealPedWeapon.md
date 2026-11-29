---
ns: WEAPON
confidence: rage.tools estimate low
---
## _CONCEAL_PED_WEAPON

```c
// 0x4EE5B0CDE747CC22
void _CONCEAL_PED_WEAPON(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A7FE90",
 "calls": 116,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "WEAPON::_CONCEAL_PED_WEAPON",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool) FUN_144abb5d0: weapon component FUN_1450e1520, FUN_141a899a0 request {0 if bool else 2, 3}: the request 0x91C88489/0xF3EC1BE5 issue without their +0x10 bit 25; sorts CLEAR_VEHICLE_ROUTE_HISTORY..CONTROL_LANDING_GEAR; no new evidence"
}
```
