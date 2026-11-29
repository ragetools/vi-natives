---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_SPEEDS_UP_IN_COMBAT

```c
// 0x3DF58423E9949391
void _SET_VEHICLE_SPEEDS_UP_IN_COMBAT(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A947E0",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_SPEEDS_UP_IN_COMBAT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> 144a9c360: vehicle component 0x12 (1450572a0) +0x10 bit 21 = bool, notify 0x15; always 1, on hostile vehicles beside SET_PED_COMBAT_ATTRIBUTES, TASK_COMBAT_HATED_TARGETS, SET_ENTITY_ONLY_DAMAGED_BY_PLAYER; bracket SET_VEHICLE_SIREN..SET_VEHICLE_STAYS_FROZEN_WHEN_CLEANED_UP; meaning from the earlier estimate"
}
```
