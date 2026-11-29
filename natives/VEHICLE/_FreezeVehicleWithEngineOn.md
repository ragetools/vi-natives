---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _FREEZE_VEHICLE_WITH_ENGINE_ON

```c
// 0xB9CC3597CC6ED20C
void _FREEZE_VEHICLE_WITH_ENGINE_ON(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A81A30",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_FREEZE_VEHICLE_WITH_ENGINE_ON",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) void: sets bit 18 of +0x10 of component 1408a1820; scripts set it to 1 on a parked vehicle and 0 on cleanup, beside SET_VEHICLE_KEEP_ENGINE_ON_WHEN_ABANDONED; the model's estimate"
}
```
