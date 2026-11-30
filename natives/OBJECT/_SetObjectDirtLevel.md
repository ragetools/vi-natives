---
ns: OBJECT
aliases: ["_SET_PROP_DIRT_LEVEL"]
confidence: rage.tools estimate low
---
## _SET_OBJECT_DIRT_LEVEL

```c
// 0x5E4DAB1B523144E7
void _SET_OBJECT_DIRT_LEVEL(Object p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C17A10",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_OBJECT_DIRT_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "Object draw handler extension 0x15 (144f56f90, same as SET_VEHICLE_DIRT_LEVEL/_RESET_ALL_VEHICLE_DIRT) stores the float at +0x13c and refreshes via the PERSCHAR dirt-intensity function; one call passes 0.15"
}
```
