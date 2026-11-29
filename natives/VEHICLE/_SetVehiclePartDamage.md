---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _SET_VEHICLE_PART_DAMAGE

```c
// 0x7D6D6C67FD875D32
void _SET_VEHICLE_PART_DAMAGE(Entity p0, int p1, float p2, BOOL p3, BOOL p4, Entity p5, int p6);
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
 "rva": "0x02B79400",
 "calls": 44,
 "arg_cells": 9,
 "return_cells": 0,
 "evidence": "(veh, part hash, float, bool, bool, source entity, weapon); part lookup then FUN_14205bbe0(comp, part, amount, ..); scripts pass 800/999/333/1000 after reading 0x3AF9 and comparing it to the same numbers"
}
```
