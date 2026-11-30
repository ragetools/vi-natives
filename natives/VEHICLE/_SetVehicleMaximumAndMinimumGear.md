---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _SET_VEHICLE_MAXIMUM_AND_MINIMUM_GEAR

```c
// 0xAD1695F626AD9EE8
void _SET_VEHICLE_MAXIMUM_AND_MINIMUM_GEAR(Vehicle p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A93D90",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(vehicle, int max, int min) -> 144a9cd60: component 145056860 +0x10 -> 1424e58a0: +0xd8 = min(max, count-1) (-1 = count-1, count at +0xd4), +0xdc = max(min,0), and clamps the current/next values +0xc4/+0xcc into the range; the caller passes 0x5480F51BCA4DD119(veh), which returns the same +0xd4 count, and 1; gearbox reading inferred from the count/current pair; bracket SET_VEHICLE_MAX_SPEED..SET_VE"
}
```
