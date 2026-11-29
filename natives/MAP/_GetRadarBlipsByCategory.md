---
ns: MAP
confidence: rage.tools estimate low
---
## _GET_RADAR_BLIPS_BY_CATEGORY

```c
// 0x85C1827BF34DD7A0
void _GET_RADAR_BLIPS_BY_CATEGORY(Any* p0, Any* p1, Any* p2, Any* p3, Any p4, Any p5, Any p6, Any p7);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:

## Research
```json
{
 "rva": "0x044BF400",
 "calls": 1,
 "arg_cells": 8,
 "return_cells": 0,
 "estimate": "MAP::_GET_RADAR_BLIPS_BY_CATEGORY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f5130(8 out arrays): manager DAT_149e24dc0, FUN_14226c9c0 for categories 0..7 fills eight lists, each turned into a script array (FUN_140aeb590); shared reads local_0[0] as a blip with GET_BLIP_COORDS; what the categories are is unknown; sorts _GET_PED_TASK_TARGET_ENTITY..GET_SCRIPT_TASK_STATUS"
}
```
