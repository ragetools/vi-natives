---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _TRIGGER_VEHICLE_ACTION

```c
// 0x128FB78EEF05D67F
void _TRIGGER_VEHICLE_ACTION(Entity p0, int p1, int p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03826BA0",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "VEHICLE::_TRIGGER_VEHICLE_ACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (veh, action hash, int, bool): 143826c00: +0x10a0 +0x2b40 manager (145ef4670) -> 1438197d0; script calls it in the branch that does not toggle SET_VEHICLE_ENGINE_ON for action 0x60FFB827; noun is a guess"
}
```
