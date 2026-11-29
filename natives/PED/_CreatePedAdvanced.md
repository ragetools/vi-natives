---
ns: PED
aliases: ["VI_CREATE_PED_ASYNC"]
confidence: rage.tools estimate low
---
## _CREATE_PED_ADVANCED

```c
// 0x84FAC91ED5FE7B56
Any _CREATE_PED_ADVANCED(Any p0, Vector3 p1, float p2, BOOL p3, BOOL p4, BOOL p5, Any p6, Any p7, int p8, BOOL p9, Entity p10, int p11);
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

## Return value

## Research
```json
{
 "rva": "0x04BC8CF0",
 "calls": 3,
 "arg_cells": 14,
 "return_cells": 1,
 "estimate": "PED::_CREATE_PED_ADVANCED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (model, pos, heading, b, b, b, -, rot vec3, b, ptr, delegate, line) -> Task: FUN_144bedab0 -> ped create core FUN_14115b2f0 with its 4th arg 0; 14 cells; the five async creators 0x84FA < 0xC3A8 < 0x2871 < 0xCF90 < 0x0565 lie between _CREATE_PED_GROUP_WITH_FORMATION and _CREATE_PERSISTENT_CHARACTER; ADVANCED is a placeholder",
 "scripthook_vi_guess": "VI_CREATE_PED_ASYNC",
 "scripthook_vi_confidence": "inferred-medium"
}
```
