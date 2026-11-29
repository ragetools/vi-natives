---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _ENABLE_VEHICLE_TURRET

```c
// 0x5EACBDEB0F91A9D4
void _ENABLE_VEHICLE_TURRET(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A813E0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "VEHICLE::_ENABLE_VEHICLE_TURRET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, int, bool) void: component 14518cf60 (next to the vehicle weapons component 14518cf10), walks its item list (+0x28, count +0x24) and calls 1424ffdb0(item, int, bool) on items whose kind (vfunc +0x40) is 3; literals 1 and 2; must sort between ENABLE_VEHICLE_D.. and 0x0BD6 (EQUIP_); a guess"
}
```
