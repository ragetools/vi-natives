---
ns: PED
aliases: ["VI_CREATE_PED_ASYNC", "_CREATE_PED_ADVANCED"]
confidence: rage.tools estimate low
---
## _CREATE_PED_OUTFIT_VARIANT

```c
// 0x84FAC91ED5FE7B56
Any _CREATE_PED_OUTFIT_VARIANT(Any p0, Vector3 p1, float p2, BOOL p3, BOOL p4, BOOL p5, Any p6, Any p7, int p8, BOOL p9, Entity p10, int p11);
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
 "estimate": "PED::_CREATE_PED_OUTFIT_VARIANT",
 "estimate_confidence": "low",
 "estimate_evidence": "(model, pos, heading, b x4, rot, b, ptr, token, type) -> Task<Handle>: ped create core FUN_14115b2f0 with its 4th arg 0 and one more bool than 0xC3A8; scripts await it for an entity",
 "scripthook_vi_guess": "VI_CREATE_PED_ASYNC",
 "scripthook_vi_confidence": "inferred-medium"
}
```
