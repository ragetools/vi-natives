---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _GET_VEHICLE_PART_GROUP_DAMAGE

```c
// 0x93C629215C54A852
float _GET_VEHICLE_PART_GROUP_DAMAGE(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x02B78DC0",
 "calls": 20,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(veh, group hash) -> float; FUN_140389a50 finds the group in the model list (+0x2c/+0x30, 0x18 stride) and FUN_144f7c510(dmgcomp, entry, 1000) normalises; a script reads it, adds 0.1*frame time and writes it back *1000 through 0xAE3C, then checks > 0.75 (rising = damage)"
}
```
