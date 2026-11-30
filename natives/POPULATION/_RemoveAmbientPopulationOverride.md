---
ns: POPULATION
aliases: ["_REMOVE_AMBIENT_DENSITY_OVERRIDE"]
confidence: rage.tools estimate low
---
## _REMOVE_AMBIENT_POPULATION_OVERRIDE

```c
// 0xCEB595D07A05F84F
void _REMOVE_AMBIENT_POPULATION_OVERRIDE();
```

## Research
```json
{
 "rva": "0x04505550",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "POPULATION::_REMOVE_AMBIENT_POPULATION_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144513620 zeroes globals 0x1492db2c0..0x1492db330 and frees two arrays there; two calls before 0xCC94A82A03884C23(playerPed, 0). What the globals hold is unknown."
}
```
