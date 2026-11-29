---
ns: TASK
confidence: rage.tools estimate low
---
## _SUB_TASK_PED_WITH_ENTITY

```c
// 0xA7EBF496566D6210
void _SUB_TASK_PED_WITH_ENTITY(Entity p0, int p1, unsigned int p2, int p3, int p4, Entity p5, Entity p6, unsigned int p7, float p8, BOOL p9);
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
* **p8**:
* **p9**:

## Research
```json
{
 "rva": "0x04465080",
 "calls": 27,
 "arg_cells": 13,
 "return_cells": 0,
 "estimate": "TASK::_SUB_TASK_PED_WITH_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 13 cells (ped, int, float, int, int, entity, entity, hash, float, bool) -> 14447b930: ped resolved by 14526e340, task built (1409c7a60/14344a4d0) and given via 141a5f680 like 0x9610; hashes 0xA6DAD20A/0x53D142F1/0xCD09FCED unresolved; placeholder word as 0x9610"
}
```
