---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _SET_VEHICLE_PART_GROUP_DAMAGE

```c
// 0xAE3C5DD8D5A27CA5
void _SET_VEHICLE_PART_GROUP_DAMAGE(Entity p0, unsigned int p1, float p2, BOOL p3, BOOL p4, Entity p5, int p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x02B79510",
 "calls": 47,
 "arg_cells": 9,
 "return_cells": 0,
 "evidence": "(veh, group hash, float, bool, bool, float, source, weapon); group-level twin of 0x7D6D; a script writes back (0x93C6(veh,g)+0.1*frametime)*1000 for the same group 0xF417C29A"
}
```
