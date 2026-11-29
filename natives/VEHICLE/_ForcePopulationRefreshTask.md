---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _FORCE_POPULATION_REFRESH_TASK

```c
// 0xAACEC5D9D51B3526
Any _FORCE_POPULATION_REFRESH_TASK(int p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A81790",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "VEHICLE::_FORCE_POPULATION_REFRESH_TASK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int flags, cancellation token, int) -> Task: as 0x8D38 without coordinates (145baf100(flags & 3, {0}, task)); every caller passes 0x8000002E and polls the task"
}
```
