---
ns: POPULATION
aliases: ["GET_SAVED_PLAYER_STATE"]
confidence: rage.tools estimate low
---
## _GET_POPULATION_SET_MODELS_FOR_HASHES

```c
// 0xCAD84A37FF790367
void _GET_POPULATION_SET_MODELS_FOR_HASHES(Any p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045015F0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "POPULATION::_GET_POPULATION_SET_MODELS_FOR_HASHES",
 "estimate_confidence": "low",
 "estimate_evidence": "collects the nonzero hashes of a script array, resolves them through FUN_143b6ec10 and writes each result's +0x118 (the model field 0x57CE returns) into the out array; story000 passes a one-element hash array"
}
```
