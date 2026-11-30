---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _GET_VEHICLE_PART_MAX_DAMAGE

```c
// 0x127FAA37E18754BC
float _GET_VEHICLE_PART_MAX_DAMAGE(Vehicle p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x02B78E30",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(veh, part) -> float: 142b7b380 returns entry override (+8) else def+0x10->+8, or the model list value without a component; scripts divide 3AF9(part) by it and pass it as the value to _SET_VEHICLE_PART_DAMAGE to wreck the part; sorts _GET_VEHICLE_PART_GROUP_DAMAGE < M < _GET_VEHICLE_PART_PARAMETER; pairs E328"
}
```
