---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_CLAIMED_BY_PLAYER

```c
// 0x50A8695BA4DD157D
void _SET_VEHICLE_CLAIMED_BY_PLAYER(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A925D0",
 "calls": 46,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_CLAIMED_BY_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> component 0x3b (1412b3d10, added when enabling) flag +0x10 bit11 cleared when true and set when false, notify index 0xb; callers intro missions with SET_TRANSPORT_CONFIG_FLAG, SET_VEHICLE_STRONG, SET_VEHICLE_IS_CONSIDERED_BY_PLAYER; meaning guessed"
}
```
