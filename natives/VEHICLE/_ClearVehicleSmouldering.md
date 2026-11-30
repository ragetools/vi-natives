---
ns: VEHICLE
aliases: ["_CLEAR_VEHICLE_STATE_COUNTER"]
confidence: rage.tools estimate low
---
## _CLEAR_VEHICLE_SMOULDERING

```c
// 0x4DE55F6043573D55
void _CLEAR_VEHICLE_SMOULDERING(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A7FDA0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_CLEAR_VEHICLE_SMOULDERING",
 "estimate_confidence": "low",
 "estimate_evidence": "Fire component (getter shared with STOP_ENTITY_FIRE) +0x244 = 0; when the bool is set walks the entity's effect entries and stops fire/smoke effects (paths shared with STOP_ENTITY_FIRE); scripts use it as the off branch of 0x3D3EFDBC5EF45AE0(veh, 10000.0)."
}
```
