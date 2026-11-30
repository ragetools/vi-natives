---
ns: ENTITY
aliases: ["_SET_ELEMENT_INDEX_FOR_GUID"]
confidence: rage.tools estimate low
---
## _SET_DURABILITY

```c
// 0x2476D3254738006C
void _SET_DURABILITY(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8F300",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_DURABILITY",
 "estimate_confidence": "low",
 "estimate_evidence": "(2-cell guid, int16): hashes the guid (SetRain-shared key fn) and stores the short in map 14a922cf8/d00; gamemodes writes getter 0x88F0FDBEF5048BA8(g) +/- delta back, so it is the setter of that per-guid index."
}
```
