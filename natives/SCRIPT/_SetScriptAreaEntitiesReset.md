---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SET_SCRIPT_AREA_ENTITIES_RESET

```c
// 0xB07552FE99D2DBBD
void _SET_SCRIPT_AREA_ENTITIES_RESET(int p0);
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
 "estimate": "SCRIPT::_SET_SCRIPT_AREA_ENTITIES_RESET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (script area id); 144f1f810 area, 142feb370 walks the entity list DAT_149e24ca0 (count DAT_149e24c9c), tests position +0x70 with the area shape vf+0x40, and sets +0x15c = 0 (1440b93b0); area from _TAG_GET_AREA, before CLEAR_PED_TASKS; follows the packet bracket SET_BLIP_SCALE < x < TASK_CLEAR_LOOK_AT (this block may really be a CL... run, see report)"
}
```
