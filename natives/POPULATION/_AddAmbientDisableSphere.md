---
ns: POPULATION
confidence: rage.tools estimate low
---
## _ADD_AMBIENT_DISABLE_SPHERE

```c
// 0xB3396977EDBC959E
void _ADD_AMBIENT_DISABLE_SPHERE(Vector3 p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044FBC10",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "POPULATION::_ADD_AMBIENT_DISABLE_SPHERE",
 "estimate_confidence": "low",
 "estimate_evidence": "Stores (coords, radius) in a ring at 0x149e439b0 (count 0x149e439a4) of the population manager 0x149e42260 and clears byte +0x74 on objects inside it (FUN_142d088b0); scripts pass a ped's coords and 20.0."
}
```
