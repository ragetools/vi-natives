---
ns: PED
confidence: rage.tools estimate low
---
## _REQUEST_GESTURE_TOWARDS_ENTITY

```c
// 0x13CB5954F167AFCE
void _REQUEST_GESTURE_TOWARDS_ENTITY(Entity p0, int p1, Entity p2, float p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04BD4830",
 "calls": 2,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "PED::_REQUEST_GESTURE_TOWARDS_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, hash, entity, float) -> 144be50f0: needs move component 144d9f7c0 and component 0xC; computes the heading from ped to entity (+0x70 positions, atan2, fmod 2pi), writes param 0xAB6645AA = hash and 0x61707FA6 = float on 144e6e9f0, triggers +0x1fd0; nieauthored passes joaat(\"Beckon\") and -90.0; kept below 0x656E REQUEST_MOTION_TYPE_ASSET (REQUEST_G < REQUEST_M), which makes the "
}
```
