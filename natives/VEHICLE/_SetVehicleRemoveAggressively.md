---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_REMOVE_AGGRESSIVELY

```c
// 0x045FA25F3C663376
void _SET_VEHICLE_REMOVE_AGGRESSIVELY(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A943B0",
 "calls": 105,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_REMOVE_AGGRESSIVELY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) component 0x26 +0x14 bit 1; called with 1 just before SET_VEHICLE_AS_NO_LONGER_NEEDED; the in-bracket list names SET_VEHICLE_RESPECTS_LOCKS_WHEN_HAS_DRIVER / SET_VEHICLE_REMOVE_AGGRESSIVE_CARJACK_MISSION match neither the use nor the cells"
}
```
