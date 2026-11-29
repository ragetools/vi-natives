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
 "estimate_evidence": "confidence:low: (float) -> thunk_FUN_143b6e490 stores it in DAT_146d31b58 only if 0..1; FUN_140040580 takes min(b58, budget) as the multiplier FUN_140040610 applies to a spawn count (max - current); worldevents density helper calls it for flag 1024 beside SET_RANDOM_BOATS/TRAINS; its twin 0x78EDA3613BACC1C1 (b54, shipped as SET_AI_WEAPON_DAMAGE_MODIFIER) is the override"
}
```
