---
ns: PED
aliases: ["_GET_CAN_PED_NAVIGATE_TO_COORD"]
confidence: rage.tools estimate low
---
## _GET_BEST_ROUTE_TO_COORD_EXISTS

```c
// 0x96F1441FCF093B9A
BOOL _GET_BEST_ROUTE_TO_COORD_EXISTS(Ped p0, Vector3 p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A82230",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "PED::_GET_BEST_ROUTE_TO_COORD_EXISTS",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped, coords, float) -> bool via 14433b2c0, which reads the local player state (+0x594, ped type flag) and calls a route/query function with the coords and float. Story script stores the byte before a nav-mesh task. Noun guessed to fit the window."
}
```
