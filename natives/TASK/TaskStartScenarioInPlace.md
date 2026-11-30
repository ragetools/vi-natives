---
ns: TASK
aliases: ["_TASK_START_SCENARIO_IN_PLACE_2"]
confidence: rage.tools exe-behaviour+list-signature-differs
---
## TASK_START_SCENARIO_IN_PLACE

```c
// 0xD3102DEA56E81C60
void TASK_START_SCENARIO_IN_PLACE(Ped p0, Entity p1, const char* p2, int p3, BOOL p4, float p5, BOOL p6);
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
 "rva": "0x044C8680",
 "calls": 13,
 "arg_cells": 9,
 "return_cells": 0,
 "evidence": "(ped, scenario string (2 cells, string-unpack), int, int, floats) -> FUN_1444dd820, script task 0xb6, the same as TASK_START_SCENARIO_IN_PLACE_HASH; GTA V name, untaken, sorts right after _HASH ('_' below end of name)"
}
```
