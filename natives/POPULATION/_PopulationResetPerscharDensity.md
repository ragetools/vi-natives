---
ns: POPULATION
confidence: rage.tools estimate low
---
## _POPULATION_RESET_PERSCHAR_DENSITY

```c
// 0xC5F52DB2A1AC9E26
void _POPULATION_RESET_PERSCHAR_DENSITY();
```

## Research
```json
{
 "rva": "0x04BD38D0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "POPULATION::_POPULATION_RESET_PERSCHAR_DENSITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> thunk 14592e9a0 writes 1.0 (0x145fc6ed8) to manager DAT_14a4b9c50 +0x138; worldevents density helper calls it for flag 0x1000 when the level >= 1.0, 0x99A94129 calls it when its event hash is not in the set; pair of 0x710D; what +0x138 scales is not traced"
}
```
