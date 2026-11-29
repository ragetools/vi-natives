---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_NEVER_UNLOCKS

```c
// 0xEF7185CF3B34C7C6
void _SET_VEHICLE_NEVER_UNLOCKS(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A93F00",
 "calls": 118,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_NEVER_UNLOCKS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) component 0x12 flags +0x10 bit 12, change code 0xC; called with 1 after SET_VEHICLE_DOORS_LOCKED(v,5/7); the bracket SET_VEHICLE_MODEL_IS_SUPPRESSED..SET_VEHICLE_NO_EXPLOSION_DAMAGE_FROM_DRIVER holds only SET_VEHICLE_NAME_DEBUG/NEON_* list names, none fit"
}
```
