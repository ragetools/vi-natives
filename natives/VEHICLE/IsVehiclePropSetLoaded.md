---
ns: VEHICLE
confidence: rage.tools estimate low
---
## IS_VEHICLE_PROP_SET_LOADED

```c
// 0x2A7DC0588CE58015
BOOL IS_VEHICLE_PROP_SET_LOADED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8A540",
 "calls": 47,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::IS_VEHICLE_PROP_SET_LOADED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (veh)->bool: 144aa7190 returns 144aa71c0(veh)==6, a load-state ladder (1 no vehicle, 4 no component 0x1E, 2/3 while comp0x1E+0x2d8[0]/[1] counters nonzero, 5/6 from 144db6340+0x678 bit0); scripts test it right after HAS_TRAIN_LOADED; RDR2 name is the only untaken list name in (ON_ALL_WHEELS,SEARCHLIGHT_ON) that means a loaded state; what is loaded is not shown"
}
```
