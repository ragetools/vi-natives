---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_SCRIPTED_VEHICLE_BEHAVIOUR_FLAG

```c
// 0x587DBD5A922CB14D
void _SET_SCRIPTED_VEHICLE_BEHAVIOUR_FLAG(Vehicle p0, BOOL p1);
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
 "estimate_evidence": "(vehicle, bool): adds vehicle component 0x30022 when enabling, then its +0x10 bit 9 = bool with change notify 9; one caller (freewaychallenge) among SET_DISABLE_SUPERDUMMY and SET_VEHICLE_MAX_SPEED setup"
}
```
