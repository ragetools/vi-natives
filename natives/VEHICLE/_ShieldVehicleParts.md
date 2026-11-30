---
ns: VEHICLE
aliases: ["SET_WHEELIE_ENABLED", "_SET_WHEELS_CAN_BREAK"]
confidence: rage.tools estimate low
---
## _SHIELD_VEHICLE_PARTS

```c
// 0x8FB505306D7A104C
void _SHIELD_VEHICLE_PARTS(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A95440",
 "calls": 40,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SHIELD_VEHICLE_PARTS",
 "estimate_confidence": "low",
 "estimate_evidence": "Vehicle component slot 1 dword +0x224 bit 4 = bool; toggled with SET_VEHICLE_PART_PARAMETER and SET_ENTITY_ONLY_DAMAGED_BY_PLAYER on escort and heist vehicles, cleared together at cleanup.",
 "scripthook_vi_guess": "SET_WHEELIE_ENABLED",
 "scripthook_vi_confidence": "inferred-medium"
}
```
