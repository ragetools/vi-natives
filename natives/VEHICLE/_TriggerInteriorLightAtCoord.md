---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _TRIGGER_INTERIOR_LIGHT_AT_COORD

```c
// 0xB9B374CC2F030170
void _TRIGGER_INTERIOR_LIGHT_AT_COORD(Entity p0, Vector3 p1, float p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04A96390",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "VEHICLE::_TRIGGER_INTERIOR_LIGHT_AT_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, vec3, float, bool) -> 144a99720: vehicle component 0x16 (144ec8c40) -> 143d3b440: sets intensity slot 2 to 1.0 (140967b90, three clamped slots +0xa4), stores the point at +0x164 (vehicle-local when the bool is set) and the float at +0x38; the only caller runs right after 0xF572 (estimated SET_INTERIOR_LIGHT_COLOUR, 216,136,191) with a ped's coords and 10.0; light reading "
}
```
