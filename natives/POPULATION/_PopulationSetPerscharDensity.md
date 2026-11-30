---
ns: POPULATION
confidence: rage.tools estimate low
---
## _POPULATION_SET_PERSCHAR_DENSITY

```c
// 0x710D79102609B4E2
void _POPULATION_SET_PERSCHAR_DENSITY(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD3910",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "POPULATION::_POPULATION_SET_PERSCHAR_DENSITY",
 "estimate_confidence": "low",
 "estimate_evidence": "clamps the float to [0,1] and writes DAT_14a4b9c50 +0x138; worldevents passes a density level for flag 0x1000, heists pass 0"
}
```
