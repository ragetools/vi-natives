---
ns: VEHICLE
aliases: ["_SET_ALL_VEHICLE_GENERATORS_DISABLED_FOR_VOLUME"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_ALL_VEHICLE_GENERATORS_ACTIVE_WITHIN_VOLUME

```c
// 0x0F2D2B4ABDB00346
void _SET_ALL_VEHICLE_GENERATORS_ACTIVE_WITHIN_VOLUME(int volume, BOOL p1, BOOL p2);
```

## Parameters
* **volume**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A8DEF0",
 "calls": 194,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(volume or -1, bool, bool) builds a type-4 generator request with both bools and sends it through 143103790, the path SET_ALL_VEHICLE_GENERATORS_ACTIVE(_IN_AREA/_IN_VOLUME) use; scripts pass (volume, 0, 0) to stop generators",
 "estimate": "VEHICLE::_SET_ALL_VEHICLE_GENERATORS_DISABLED_FOR_VOLUME",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among ROLL_UP_WINDOW < SET_AIRCRAFT_PILOT_SKILL_NOISE_SCALAR < SET_ALL_VEHICLE_GENERATORS_ACTIVE_IN_AREA < SET_ALL_VEHICLE_GENERATORS_ACTIVE_IN_VOLUME < SET_ALL_VEHICLE_GENERATORS_DISABLED_FOR_VOLUME < SET_ALL_VEHICLE_GENERATORS_ACTIVE < SET_ALLOW_ANY_WEAPON_DROP < SET_ALLOW_VEHICLE_EXPLODES_ON_CONTACT < SET_AMBIENT_VEHICLE_RANGE_MULTIPLIER_THIS_FRAME; "
}
```
