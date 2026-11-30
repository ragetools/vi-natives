---
ns: TASK
confidence: rage.tools estimate low
---
## _IS_PED_WATCHING_PED

```c
// 0xB8E5B1CB4CD9C024
BOOL _IS_PED_WATCHING_PED(Ped p0, Ped p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044C0A40",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "TASK::_IS_PED_WATCHING_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_145e533a0: first ped needs component slot 0x33; true when the second runs task 0xDD with +0x43c set and flag, else a probe from the first ped's position; story fails with code 13 when the player is watched"
}
```
