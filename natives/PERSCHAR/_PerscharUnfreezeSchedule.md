---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _PERSCHAR_UNFREEZE_SCHEDULE

```c
// 0x2C6092785D4E7007
void _PERSCHAR_UNFREEZE_SCHEDULE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD3420",
 "calls": 38,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_PERSCHAR_UNFREEZE_SCHEDULE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: perschar handle -> FUN_144be6080: resolver FUN_140445600, *(rec+0x28)+0x41 = 0, the flag 0xFDDFBFA4BF97F79E sets; followed in scripts by _RETASK_PERSISTENT_CHARACTER"
}
```
