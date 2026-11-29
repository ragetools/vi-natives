---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _ARE_ALL_VEHICLE_PARTS_INTACT_IN_GROUP

```c
// 0x79CE36F6A8616FA2
BOOL _ARE_ALL_VEHICLE_PARTS_INTACT_IN_GROUP(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A7EA70",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "VEHICLE::_ARE_ALL_VEHICLE_PARTS_INTACT_IN_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, int) -> bool: component 144e9dbe0; index validated by 143d1ddc0(+0x6c,+0x70) then 143d40950(component, index); gamemodes calls it in loops with an index; before ARE_ALL_VEHICLE_WINDOWS_INTACT"
}
```
