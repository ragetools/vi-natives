---
ns: PED
confidence: rage.tools estimate low
---
## _REQUEST_PED_STATE

```c
// 0x8618285D86AEC909
void _REQUEST_PED_STATE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C23C0",
 "calls": 28,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_REQUEST_PED_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f1ce0(ped, hash): component FUN_144ef6280 (class 0x60000, the one _HAS_PED_ACTIVE_STATE reads) -> FUN_142d9ef50(hash); scripts call it when 0x5342057DE5A227FD(ped, hash) is false, after TASK_CONFRONT and scenario exits; state hashes unresolved"
}
```
