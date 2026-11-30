---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _FIND_VEHICLE_PART

```c
// 0x282FA1C2890CEA5F
BOOL _FIND_VEHICLE_PART(Vehicle p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x02B78C00",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(veh, part hash, &out) -> bool: 142b7b970 looks the hash up in the damage component part list +0x14c/+0x150 (1414498f0 compares *entry->def) and writes the matched def's hash; scripts pass the out to _DISABLE_VEHICLE_PART_BREAKING; bracket _ENABLE_VEHICLE_PART_BREAKING.._GET_VEHICLE_PART_GROUP_DAMAGE"
}
```
