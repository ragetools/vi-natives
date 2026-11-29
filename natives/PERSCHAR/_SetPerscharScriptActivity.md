---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _SET_PERSCHAR_SCRIPT_ACTIVITY

```c
// 0x6878AF0098D7DBAE
void _SET_PERSCHAR_SCRIPT_ACTIVITY(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDB000",
 "calls": 11,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_SET_PERSCHAR_SCRIPT_ACTIVITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (character hash, hash): FUN_145926120 -> perschar table FUN_144fcd1c0(hash) -> FUN_141c3a180 stores the hash at +0x1c, a pointer resolved by FUN_1412c2690(hash) at +0x128 and clears +0x18 (0 clears it); scripts call it just before _SET_PERSCHAR_SCHEDULE and _RETASK_PERSISTENT_CHARACTER and reset it with 0 together with the schedule; what the hash names is unknown; must sort after S"
}
```
