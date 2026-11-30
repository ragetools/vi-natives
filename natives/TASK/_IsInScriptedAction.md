---
ns: TASK
confidence: rage.tools estimate low
---
## _IS_IN_SCRIPTED_ACTION

```c
// 0x28F0B909D4C23165
BOOL _IS_IN_SCRIPTED_ACTION(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BFFB0",
 "calls": 31,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_IS_IN_SCRIPTED_ACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f4670: ped intelligence +0x350 task list holds type 0x1CB or 0x1CC; called on the player in discoverables/clubscuffle to skip or abort while busy; tasks unidentified"
}
```
