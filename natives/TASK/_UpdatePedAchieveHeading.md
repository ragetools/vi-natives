---
ns: TASK
aliases: ["_UPDATE_PED_TASK_HEADING_TARGET"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _UPDATE_PED_ACHIEVE_HEADING

```c
// 0x23484B47EED61BC4
void _UPDATE_PED_ACHIEVE_HEADING(Ped p0, float heading);
```

## Parameters
* **p0**:
* **heading**:

## Research
```json
{
 "rva": "0x044CBBE0",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Builds a ped task sequence: stay-in-cover off, TaskAchieveHeading(heading), stay-in-cover on, then applies it to the ped. Used in cutscene-style scripts with a ped and a heading value. | third blind reading agrees: _UPDATE_TASK_ACHIEVE_HEADING"
}
```
