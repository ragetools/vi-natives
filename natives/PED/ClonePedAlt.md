---
ns: PED
confidence: rage.tools estimate medium
---
## CLONE_PED_ALT

```c
// 0xF6BF758C39719D5A
Any CLONE_PED_ALT(Entity p0, BOOL p1, BOOL p2, BOOL p3, BOOL p4, Any p5, int p6);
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
 "rva": "0x04BC89C0",
 "calls": 3,
 "arg_cells": 8,
 "return_cells": 1,
 "estimate": "PED::CLONE_PED_ALT",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: (ped, bool, bool, -, bool, delegate, line) -> Task: FUN_144bedf60 = clone core FUN_145c4f370(ped, 0, b, b, b, 6) with async completion (FUN_14192d3c0), identical to 0x8028 except that second argument 0; GTA V names, ALT < plain matches address order (0x89c0 < 0x8a50); cells differ from GTA V (async delegate added)"
}
```
