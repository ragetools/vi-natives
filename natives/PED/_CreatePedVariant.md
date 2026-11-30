---
ns: PED
aliases: ["_CREATE_PED_LOCAL"]
confidence: rage.tools estimate low
---
## _CREATE_PED_VARIANT

```c
// 0xCF902F3C2A90438D
Any _CREATE_PED_VARIANT(int p0, Vector3 p1, float p2, BOOL p3, BOOL p4, BOOL p5, Any p6, BOOL p7, float p8, Any p9, int p10);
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
 "rva": "0x04BC8F60",
 "calls": 1,
 "arg_cells": 12,
 "return_cells": 1,
 "estimate": "PED::_CREATE_PED_VARIANT",
 "estimate_confidence": "low",
 "estimate_evidence": "same 12 cells as 0x0565; FUN_144beda10 -> base create core FUN_14115af50 with its flag arg 0 where 0x0565 passes 1; native.cs async wrapper"
}
```
