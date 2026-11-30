---
ns: POPULATION
confidence: rage.tools estimate low
---
## _SET_MAX_POPULATION_SPAWN_MULTIPLIER

```c
// 0x370CEFE995818886
void _SET_MAX_POPULATION_SPAWN_MULTIPLIER(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04506C90",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "POPULATION::_SET_MAX_POPULATION_SPAWN_MULTIPLIER",
 "estimate_confidence": "low",
 "estimate_evidence": "(float) -> FUN_144512260 stores global DAT_146d31b58 only if 0..1; spawn code takes min(b58, budget) as a spawn-count multiplier; worldevents calls it beside SET_AMBIENT_VEHICLE_RANGE_MULTIPLIER_THIS_FRAME"
}
```
