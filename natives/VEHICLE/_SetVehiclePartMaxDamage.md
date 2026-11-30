---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _SET_VEHICLE_PART_MAX_DAMAGE

```c
// 0xE328B8CEB1FC19FA
void _SET_VEHICLE_PART_MAX_DAMAGE(Vehicle p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x02B795A0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(veh, part, float): 142b79710 finds the part on component 0x15; if value == def default (def+0x10->+8) clears the override (142b79830) else stores it (142b79860, entry+8, the value 127F reads); script sets 500 and 300 beside SET_VEHICLE_STRONG; sorts _SET_VEHICLE_PART_GROUP_DAMAGE < M < _SET_VEHICLE_PART_PARAMETER"
}
```
