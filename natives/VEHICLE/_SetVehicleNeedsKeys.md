---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_NEEDS_KEYS

```c
// 0xE0EF4FFB6A7C23C7
void _SET_VEHICLE_NEEDS_KEYS(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A93EA0",
 "calls": 65,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_NEEDS_KEYS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> component 0x12 (1450572a0, the fuel-like entries) flag +0x10 bit13, notify index 0xd; callers mechanicintro, murderisland, mostly beside SET_VEHICLE_DOORS_LOCKED; bracket SET_VEHICLE_MODEL_IS_SUPPRESSED..SET_VEHICLE_NO_EXPLOSION_DAMAGE_FROM_DRIVER (SET_VEHICLE_NEEDS_TO_BE_HOTWIRED is taken); guessed"
}
```
