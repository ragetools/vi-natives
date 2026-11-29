---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _PRESERVE_VEHICLE_FULL_PHYSICS

```c
// 0x06F21BD7CCDA4770
void _PRESERVE_VEHICLE_FULL_PHYSICS(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8C650",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_PRESERVE_VEHICLE_FULL_PHYSICS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> component 144da0df0 +0x10 bit 0x100 (atomic set/clear); a caller passes !toggle right after SET_DISABLE_SUPERDUMMY(veh, toggle); meaning of the bit guessed"
}
```
