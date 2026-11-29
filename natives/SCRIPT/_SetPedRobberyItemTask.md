---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SET_PED_ROBBERY_ITEM_TASK

```c
// 0x9666E63C9AF239FB
void _SET_PED_ROBBERY_ITEM_TASK(Entity p0, int p1, int p2, int p3, Entity p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x0446A290",
 "calls": 2,
 "arg_cells": 7,
 "return_cells": 0,
 "estimate": "SCRIPT::_SET_PED_ROBBERY_ITEM_TASK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, site, type, index, 2-cell struct); 14446b430: ped, robbery item 1417ac740(site,type,index) with +0x10 set, 142dfec80(ped, item): item vf238 target, ped task tree (144f3aef0) +0x4d0 gets task 0x4a; scripts pass (ped, site, 2, 0); sorts after SET_FOCUS_POS_AND_VEL"
}
```
