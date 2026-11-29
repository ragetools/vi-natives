---
ns: PED
confidence: rage.tools estimate low
---
## _CREATE_PED_FROM_MODEL_SET

```c
// 0x2871A7B6560A108E
Any _CREATE_PED_FROM_MODEL_SET(int p0, Vector3 p1, float p2, BOOL p3, BOOL p4, BOOL p5, Any* p6, BOOL p7, float p8, Any p9, int p10);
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
 "rva": "0x04BC8E80",
 "calls": 1,
 "arg_cells": 12,
 "return_cells": 1,
 "estimate": "PED::_CREATE_PED_FROM_MODEL_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (set hash, pos, heading, b, b, b, ptr, b, rot, delegate, line) -> Task: FUN_14115aa20 looks the hash up in DAT_14a9ec8e0 (FUN_1406dfd70), picks an entry with that record's random generator (FUN_14115abc0, rng at +0x98), then runs 0x0565's core FUN_14115ab20; 'model set' inferred from the weighted pick"
}
```
