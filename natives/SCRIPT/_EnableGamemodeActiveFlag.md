---
ns: SCRIPT
aliases: ["_ENABLE_SCRIPT_GLOBAL_FLAG"]
confidence: rage.tools estimate low
---
## _ENABLE_GAMEMODE_ACTIVE_FLAG

```c
// 0x6674573ADCBC327A
void _ENABLE_GAMEMODE_ACTIVE_FLAG(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x0445D4B0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_ENABLE_GAMEMODE_ACTIVE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "(bool): stores the bool in global 149df7850 (145f18000); gamemodes passes 1 on init and 0 on teardown; feature unknown"
}
```
