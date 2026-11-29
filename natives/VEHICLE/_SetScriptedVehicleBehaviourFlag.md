---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_SCRIPTED_VEHICLE_BEHAVIOUR_FLAG

```c
// 0x587DBD5A922CB14D
void _SET_SCRIPTED_VEHICLE_BEHAVIOUR_FLAG(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A91270",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_SCRIPTED_VEHICLE_BEHAVIOUR_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> 144aa0160: when enabling, adds vehicle component 0x30022 (14052a0c0) if missing, then flag +0x10 bit 9 = bool with change notify 9; one call (freewaychallenge) beside 0x8604, 0xD5DF and SET_VEHICLE_MAX_SPEED for a scripted race vehicle; meaning of the bit not read"
}
```
