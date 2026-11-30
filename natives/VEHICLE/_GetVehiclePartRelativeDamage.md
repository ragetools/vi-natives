---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _GET_VEHICLE_PART_RELATIVE_DAMAGE

```c
// 0x5D3957FD8E8CFC2D
float _GET_VEHICLE_PART_RELATIVE_DAMAGE(Vehicle p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x02B79000",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(veh, part) -> float: 142b7aef0 returns clamp(entry+0x10 / max, 0, 1) with the same max as 127F; mechaniccontact stores it per part; sorts after _GET_VEHICLE_PART_PARAMETER, before _REPAIR_VEHICLE_PART; whether +0x10 is damage or health rests on 3AF9's reading"
}
```
