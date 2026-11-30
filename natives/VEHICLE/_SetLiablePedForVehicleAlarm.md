---
ns: VEHICLE
aliases: ["_SET_LIGHT_TARGET_PED"]
confidence: rage.tools estimate low
---
## _SET_LIABLE_PED_FOR_VEHICLE_ALARM

```c
// 0x5FC35E2C773B430B
void _SET_LIABLE_PED_FOR_VEHICLE_ALARM(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A902A0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_LIABLE_PED_FOR_VEHICLE_ALARM",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle, ped or 0) -> vehicle audio component (144ec34b0, shared with START_VEHICLE_ALARM, _SET_VEHICLE_ALARM_TIME) +0x138 = registered ped ref; both callers pass a named ped right after START_VEHICLE_ALARM"
}
```
