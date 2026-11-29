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
 "estimate_evidence": "confidence:low: (coords, radius): FUN_142d08830 stores (coords, radius) in a ring at 0x149e42260+0x1750 (count 0x149e439a4) and FUN_142d088b0 clears byte +0x74 of every object in the 0x149e42260+0x428 list within the radius; scripts pass an entity's coords and 20.0; sorts before ADD_AMBIENT_SPAWN_RESTRICTION; words guessed"
}
```
