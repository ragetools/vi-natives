---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAR_POPULATION_TIME_OVERRIDE

```c
// 0x3063EDA694C26A7B
void _CLEAR_POPULATION_TIME_OVERRIDE();
```

## Research
```json
{
 "rva": "0x04BC87E0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_POPULATION_TIME_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: no args: FUN_143b6c6e0 resets the 16-byte time {h,m,s,ms} at DAT_14926ac90 and clears its active byte DAT_14926aca0; setter is 0x30C5016110C16335 (h,m,s validated <24/<60/<60 by FUN_144ebb770) in SET_PLAYER_GREET..SET_RAGDOLL; readers FUN_144ebb550/FUN_144f61c10 use it instead of the clock DAT_14ab5cdd0 when picking time-ranged entries (FUN_141b7b350); 'population' is a guess; call"
}
```
