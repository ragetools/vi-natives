---
ns: VEHICLE
aliases: ["_SET_INTERIOR_LIGHT_COLOUR"]
confidence: rage.tools estimate low
---
## _SET_INTERIOR_COLOUR

```c
// 0xF572D40E6E37C972
void _SET_INTERIOR_COLOUR(Vehicle p0, int p1, int p2, int p3);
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
 "estimate": "VEHICLE::_SET_INTERIOR_COLOUR",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle, r, g, b all < 256) -> vehicle shader effect (vehicle+0x28, 144f56f90) +0x154/+0x158/+0x15c = c/255, marks it dirty; highwayheistaccident passes (216,136,191); sorts just before the interior dirt setter"
}
```
