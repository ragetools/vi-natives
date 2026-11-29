---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_CONTROL_INPUT_DISABLED

```c
// 0xCE8D72FFBB04E340
void _SET_VEHICLE_CONTROL_INPUT_DISABLED(Entity p0, Any p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03826AE0",
 "calls": 81,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_CONTROL_INPUT_DISABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (veh, input key, bool) -> 144fdadb0 on component FUN_144ec2d10 writes entry byte +5 = -bool; scripts set brake 0x0E83633C, handbrake 0x281E61A5 and 0x72510704 together to 1 or to (p1==0); disabled versus enabled not settled"
}
```
