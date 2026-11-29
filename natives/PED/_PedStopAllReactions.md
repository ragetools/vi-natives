---
ns: PED
confidence: rage.tools estimate low
---
## _PED_STOP_ALL_REACTIONS

```c
// 0xF686A9B23F1B97C5
void _PED_STOP_ALL_REACTIONS(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD3270",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_PED_STOP_ALL_REACTIONS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> FUN_1458bdcd0(manager DAT_14a9e9050, ped): current entry FUN_1458bdd00, then FUN_142da1920(entry +0x10, ped ECS id); called with SET_BLOCKING_OF_NON_TEMPORARY_EVENTS and STOP_PED_SPEAKING; earlier estimate"
}
```
