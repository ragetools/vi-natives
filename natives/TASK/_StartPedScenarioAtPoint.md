---
ns: TASK
aliases: ["_START_RESPAWN_IN_SCRIPT_AREA"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _START_PED_SCENARIO_AT_POINT

```c
// 0x805795B80008F164
void _START_PED_SCENARIO_AT_POINT(Ped p0, int point_index);
```

## Parameters
* **p0**:
* **point_index**:

## Research
```json
{
 "rva": "0x04462F80",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Resolves ped, sets up a scenario-point use record shared with TASK_USE_SCENARIO_POINT, looks up the point by int index, starts it. Scripts pair it with a delegate callback struct. | third blind reading agrees: _START_SCENARIO_SEARCH_FOR_PED"
}
```
