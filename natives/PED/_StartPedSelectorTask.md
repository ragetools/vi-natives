---
ns: PED
confidence: rage.tools estimate low
---
## _START_PED_SELECTOR_TASK

```c
// 0x9D116AD25640C507
BOOL _START_PED_SELECTOR_TASK(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C17B70",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_START_PED_SELECTOR_TASK",
 "estimate_confidence": "low",
 "estimate_evidence": "14308ca40 needs ped component +0xa88 == 1, runs a probe and creates a task from the task pool; gamemodes calls it on PLAYER_PED_ID before reading the selector index natives 0x94DE/0xED52; the selector noun is a guess"
}
```
