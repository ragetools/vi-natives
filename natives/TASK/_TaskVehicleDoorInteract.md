---
ns: TASK
confidence: rage.tools exe-ghidra-consensus-3
---
## _TASK_VEHICLE_DOOR_INTERACT

```c
// 0x36B0DA5231CFE40B
BOOL _TASK_VEHICLE_DOOR_INTERACT(Entity p0, Any* target, int doorIndex, BOOL open);
```

## Parameters
* **p0**:
* **target**:
* **doorIndex**:
* **open**:

## Return value

## Research
```json
{
 "rva": "0x044C9020",
 "calls": 14,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "FUN_1444dab90: ped (type 3) and an interaction-target struct resolving to a vehicle (type 2); the int picks the vehicle component, interaction 9 or 0xb, mode 2-bool; scripts pass 5 (boot) with 0 right after storing an item (0x4853): open/close a door | third blind reading agrees: _TASK_VEHICLE_DOOR_INTERACTION"
}
```
