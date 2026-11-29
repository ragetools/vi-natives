---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _IS_VEHICLE_PICK_UP_ROPE_ACTIVE

```c
// 0x698DDFF64BCF35EE
BOOL _IS_VEHICLE_PICK_UP_ROPE_ACTIVE(Entity p0);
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
 "estimate": "VEHICLE::_IS_VEHICLE_PICK_UP_ROPE_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> 1438663c0: attachment component 144e4f2e0 +0x121 bit 2 and rope/hook +0xd8 set (the bit and pointer 0xB556/0xA8BD clear when removing the rope), then every entity in the rope's slots (+0x1c4 count, 0x290 stride) passes 1447694d0; the script gates INPUT_VEH_ACCELERATE handling on it"
}
```
