---
ns: POPULATION
confidence: rage.tools estimate low
---
## _REMOVE_AMBIENT_DENSITY_OVERRIDE

```c
// 0xCEB595D07A05F84F
void _REMOVE_AMBIENT_DENSITY_OVERRIDE();
```

## Research
```json
{
 "rva": "0x04505550",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "POPULATION::_REMOVE_AMBIENT_DENSITY_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> void: thunk FUN_143b6f780 zeroes globals 0x1492db2c0 and 0x1492db2fc..0x1492db330 (the decompile halts after); two calls beside SET_PED_CONFIG_FLAG; what the globals hold is unknown; sorts REMOVE_AMBIENT_AVOIDANCE_RESTRICTION..0x9CDD"
}
```
