---
ns: TASK
aliases: ["_SET_SCENARIO_POINT_FLAG"]
confidence: rage.tools exe-ghidra-medium
---
## _TASK_SET_SCENARIO_POINT_FLAG

```c
// 0x3DEEA2CBA50E6493
void _TASK_SET_SCENARIO_POINT_FLAG(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044689E0",
 "calls": 333,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Scenario point by handle (pool lookup shared with TASK_START_SCENARIO_IN_PLACE), sets/clears bit flag of bitset +0x50 unless +0x70 bit 2; scripts pass _TAG_GET_SCENARIO_POINT/FIND_SCENARIO_OF_TYPE_HASH, flag, 1. SET_SCENARIO_POINT_FLAG sorts before STOP_PLAYER_SWITCH; window is Tag..Terminate"
}
```
