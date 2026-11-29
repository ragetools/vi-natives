---
ns: PED
confidence: rage.tools estimate low
---
## _CREATE_PED_BASIC

```c
// 0xC3A8018F37C83A00
Any _CREATE_PED_BASIC(Any p0, Vector3 p1, float p2, BOOL p3, BOOL p4, Any p5, Any p6, int p7, BOOL p8, Entity p9, int p10);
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

## Return value

## Research
```json
{
 "rva": "0x04BC8DC0",
 "calls": 3,
 "arg_cells": 13,
 "return_cells": 1,
 "estimate": "PED::_CREATE_PED_BASIC",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (model, pos, heading, b, b, rot, b, ptr, delegate, line) -> Task: FUN_142145cf0 -> FUN_14115b2f0 with 4th arg 1 and one bool fewer than 0x84FA; called only from native.cs wrappers; BASIC is a placeholder"
}
```
