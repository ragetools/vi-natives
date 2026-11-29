---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _ARE_ALL_PLANE_ELEVATORS_INTACT

```c
// 0x1D91856CFCC36D71
BOOL _ARE_ALL_PLANE_ELEVATORS_INTACT(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A7EA10",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_ARE_ALL_PLANE_ELEVATORS_INTACT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool: plane only; 143827d90, the same all-intact test on part array +0x20/+0x28; called right before 0xF775 in the same sweep; surface guessed"
}
```
