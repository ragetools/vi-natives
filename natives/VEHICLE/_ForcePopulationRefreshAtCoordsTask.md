---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _FORCE_POPULATION_REFRESH_AT_COORDS_TASK

```c
// 0x8D383C0A47FA2ECC
Any _FORCE_POPULATION_REFRESH_AT_COORDS_TASK(Vector3 p0, int p1, Any p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04A816C0",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "VEHICLE::_FORCE_POPULATION_REFRESH_AT_COORDS_TASK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (coords, int flags, cancellation token, int) -> Task: 145d53770 wraps the token, 145baf100(flags & 3, {1, coords}, task) starts an async job whose handle is returned; scripts poll Task.get_IsCompleted; sibling of 0xAACE (no coords), mirrors the 0x8935/0x8E7C pair; that it is population is the model's estimate"
}
```
