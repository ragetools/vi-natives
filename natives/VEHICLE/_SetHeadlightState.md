---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_HEADLIGHT_STATE

```c
// 0x4F5D183C846CFE99
void _SET_HEADLIGHT_STATE(Entity p0, int p1, int p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04A8FB40",
 "calls": 37,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_HEADLIGHT_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, state<4, mode<=2, time) -> component 0x1c (144e9dbe0), 144ec4230 writes +0x60 bits 0..2 then drives clip/state playback; called right after SET_VEHICLE_LIGHTS / _SET_ENTITY_LIGHTS_ENABLED with (2,0,0), (0,0,0), (2,2,t); sibling of 0x23E82748BCEE97B8 (bits 3..5); name a guess in (SET_GLOBAL..SET_HELI_BLADES_FULL_SPEED)"
}
```
