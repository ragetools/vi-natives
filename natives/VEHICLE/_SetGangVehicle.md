---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_GANG_VEHICLE

```c
// 0xB45E11C68DBF9030
void _SET_GANG_VEHICLE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8F9F0",
 "calls": 102,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_GANG_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) component 0x12 byte +0xA0 = bool; GTA V SET_GOON_BOSS_VEHICLE (Vehicle, BOOL) fits the bracket SET_FORCE_VEHICLE_ENGINE_DAMAGE_BY_BULLET..SET_HELI_BLADES_FULL_SPEED and the cells, but nothing in the code ties it to that meaning"
}
```
