---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _ATTACH_ENTITY_TO_TOW_TRUCK

```c
// 0xDF5BB823580520A2
void _ATTACH_ENTITY_TO_TOW_TRUCK(Entity p0, Entity p1, BOOL p2, int p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x04A7EED0",
 "calls": 27,
 "arg_cells": 7,
 "return_cells": 0,
 "evidence": "(vehicle, entity, bool, int, hash) -> 14388d450: rejects carrier vehicle types 5/6 (+0xFA; the heli types GET_VEHICLE_ATTACHED_TO_CARGOBOB requires), uses the same +0xd8 slot of component 144e4f2e0 as 0x0E6ECF1C245613A7; scripts call it after SET_VEHICLE_DISABLE_TOWING(veh,0) and a not-attached check, then ACTIVATE_PHYSICS on the entity (ATM pulled by truck); sorts after ATTACH_CONTAINER_TO_HANDLE"
}
```
