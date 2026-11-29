---
ns: PED
confidence: rage.tools estimate medium
---
## CLONE_PED

```c
// 0x8028290CFD9E5C58
Any CLONE_PED(Entity p0, BOOL p1, BOOL p2, BOOL p3, BOOL p4, Any p5, int p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Return value

## Research
```json
{
 "rva": "0x04BC8A50",
 "calls": 6,
 "arg_cells": 8,
 "return_cells": 1,
 "estimate": "PED::CLONE_PED",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: same body as 0xF6BF with FUN_145c4f370(ped, 1, ...); the more called of the pair (6 calls, shared, drone races); last before the out-of-order GET_CONTROL_HOW_LONG_AGO and the COUNT_ pair; GTA V name untaken; CLONE_PED sorts after CLONE_PED_ALT since '_' < end"
}
```
