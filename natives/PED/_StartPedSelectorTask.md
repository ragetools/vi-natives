---
ns: PED
confidence: rage.tools estimate low
---
## _START_PED_SELECTOR_TASK

```c
// 0x9D116AD25640C507
BOOL _START_PED_SELECTOR_TASK(Entity p0);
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
 "estimate_evidence": "confidence:low: (ped) -> bool: 14308ca40 needs ped component 144f3e9a0 with +0xa88 == 1, runs a probe (1430773a0) and creates a task from the task pool DAT_14ab56668 (14308cdb0); gamemodes calls it on the player when 0x954E and 0x6B35 are true, then reads 0x94DE/0xED52 (index/count of list A) and 0x19A0/0x82ED (list B) to show index-of-count texts 0x4C037B15/0x967E2A52; 0x63F2 stops it; what is be"
}
```
