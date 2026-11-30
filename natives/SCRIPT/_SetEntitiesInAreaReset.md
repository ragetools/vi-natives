---
ns: SCRIPT
aliases: ["_SET_SCRIPT_AREA_ENTITIES_RESET"]
confidence: rage.tools estimate low
---
## _SET_ENTITIES_IN_AREA_RESET

```c
// 0xB07552FE99D2DBBD
void _SET_ENTITIES_IN_AREA_RESET(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044BCF60",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_SET_ENTITIES_IN_AREA_RESET",
 "estimate_confidence": "low",
 "estimate_evidence": "script area by id (144f1f810); walks the global entity handle list, tests each position against the area shape vf+0x40 and zeroes +0x15c of the entity's component; script passes _TAG_GET_AREA before CLEAR_PED_TASKS"
}
```
