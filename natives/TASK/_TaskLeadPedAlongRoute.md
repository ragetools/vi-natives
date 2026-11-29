---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_LEAD_PED_ALONG_ROUTE

```c
// 0x593B20376E51EA4A
void _TASK_LEAD_PED_ALONG_ROUTE(Entity p0, Entity p1, Any p2, Any p3, Any p4, Any p5, Any p6, Any p7, Any p8, Any p9, Any p10, Any p11, Any p12, Any p13, Any p14, Any p15, Any p16, Any p17, Entity p18, Any p19, Any* p20);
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
* **p10**:
* **p11**:
* **p12**:
* **p13**:
* **p14**:
* **p15**:
* **p16**:
* **p17**:
* **p18**:
* **p19**:
* **p20**:

## Research
```json
{
 "rva": "0x044C71F0",
 "calls": 1,
 "arg_cells": 24,
 "return_cells": 0,
 "estimate": "TASK::_TASK_LEAD_PED_ALONG_ROUTE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 24 cells (ped, ped, ..., route struct, settings object) -> script task 0x74, the same task as TASK_LEAD_AND_CONVERSE (0x74) and the same route helper FUN_144b78800; one call leads the player; sorts after TASK_LEAD_AND_CONVERSE, before 0xC16F"
}
```
