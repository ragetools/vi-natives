---
ns: TASK
confidence: rage.tools estimate low
---
## _GREET_PED

```c
// 0x4FC294013F87E677
void _GREET_PED(Entity p0, Entity p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044BF850",
 "calls": 5,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "TASK::_GREET_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f4b60(ped, ped, mode): mode 1 checks FUN_1436c4310, then builds a task FUN_1436c4c40(ped, other, mode) and gives it as script task 0x31 (FUN_141a5f680, the shared enter/interaction script task); story scripts pass modes 1..3; 0x1D67 tests the same modes and 0xAE3B the same subsystem; the greet verb is the earlier estimate; sorts after 0x2487 and before HAS_REQUESTED_CARRIAB"
}
```
