---
ns: POPULATION
aliases: ["_GET_VEHICLE_MODEL_FROM_SET"]
confidence: rage.tools estimate low
---
## _SET_POPULATION_MODEL_FROM_ASSET

```c
// 0x132937CB80C520A3
void _SET_POPULATION_MODEL_FROM_ASSET(int p0, Any* p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A8C4F0",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "POPULATION::_SET_POPULATION_MODEL_FROM_ASSET",
 "estimate_confidence": "low",
 "estimate_evidence": "Sets both outs to -1, finds record type 2 in manager DAT_14a9ec8e0 (shared with population-set natives) and fills model/index via 1414ddc10; callers use the outputs as a model when not 0/-1; name forced by window."
}
```
