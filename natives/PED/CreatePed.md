---
ns: PED
confidence: rage.tools estimate low
---
## CREATE_PED

```c
// 0x0565F19B487129C6
Any CREATE_PED(int p0, Vector3 p1, float p2, BOOL p3, BOOL p4, BOOL p5, Any* p6, BOOL p7, float p8, Any p9, int p10);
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
 "rva": "0x04BC9040",
 "calls": 1,
 "arg_cells": 12,
 "return_cells": 1,
 "estimate": "PED::CREATE_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "list-signature,confidence:low: (model, pos, heading, b, b, b, ptr, b, rot, delegate, line) -> Task: FUN_14115ab20 -> FUN_14115af50 (model info FUN_1401a3430, up to 16 hashes from the ptr array) with flag 1 -> FUN_14115b2f0; 0x2871 builds on this core; last of the five, and CREATE_PED sorts after every CREATE_PED_* name; GTA V name untaken; which of 0xCF90/0x0565 is the plain one is not settled"
}
```
