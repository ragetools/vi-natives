---
ns: VEHICLE
aliases: ["_IS_VEHICLE_PICK_UP_ROPE_ACTIVE"]
confidence: rage.tools estimate low
---
## _IS_VEHICLE_PICK_UP_ROPE_READY

```c
// 0x698DDFF64BCF35EE
BOOL _IS_VEHICLE_PICK_UP_ROPE_READY(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8A480",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_VEHICLE_PICK_UP_ROPE_READY",
 "estimate_confidence": "low",
 "estimate_evidence": "Requires the tow/hook component 144e4f2e0 (+0x121 bit 2, rope +0xd8, as _VEHICLE_IS_TOW_TRUCK) then ANDs a per-attachment test over every entity on the rope (rope natives' helpers); script gates INPUT_VEH_ACCELERATE on it."
}
```
