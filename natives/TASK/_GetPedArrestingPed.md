---
ns: TASK
confidence: rage.tools estimate low
---
## _GET_PED_ARRESTING_PED

```c
// 0x20B4D7A044EE231D
Entity _GET_PED_ARRESTING_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BF280",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "TASK::_GET_PED_ARRESTING_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: the handler resolves the ped (FUN_14526e340) and ignores it, FUN_141288090 zeroes the 2-cell result: a stub that always returns no entity in this build; criminalfail (an arrest-failure script) compares the result with a tagged entity; the name rests on that one program; sorts GET_OBJECT_*..GET_PED_DESIRED_MOVE_BLEND_RATIO"
}
```
