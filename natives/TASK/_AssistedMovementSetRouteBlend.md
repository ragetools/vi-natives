---
ns: TASK
confidence: rage.tools estimate low
---
## _ASSISTED_MOVEMENT_SET_ROUTE_BLEND

```c
// 0x4544C83986B3008B
void _ASSISTED_MOVEMENT_SET_ROUTE_BLEND(int p0, float p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A7ED20",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_ASSISTED_MOVEMENT_SET_ROUTE_BLEND",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, float, int): 144abd4a0 -> 144abd520 looks the hash up in list DAT_14a922bb0 (count 14a922bac) and applies the float and int through callbacks; a script passes (0x8C9E6843, 0, -1); bracket ARE_ANY_VEHICLE_WHEELS_DESTROYED..ASSISTED_MOVEMENT_SET_ROUTE_PROPERTIES; subsystem guessed from the bracket"
}
```
