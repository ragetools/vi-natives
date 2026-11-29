---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_INTERIOR_LIGHT_COLOUR

```c
// 0xF572D40E6E37C972
void _SET_INTERIOR_LIGHT_COLOUR(Entity p0, int p1, int p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04A90010",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_INTERIOR_LIGHT_COLOUR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, r, g, b) -> all < 256: 144f56f90(vehicle +0x28) +0x154/+0x158/+0x15c = component/255, then 1450b6bd0 refresh; highwayheistaccident passes (216, 136, 191); between 0xDC18 and 0x5575; which light is the model's estimate"
}
```
