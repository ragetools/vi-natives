---
ns: TASK
confidence: rage.tools estimate low
---
## _SET_WALK_AND_TALK_STYLE

```c
// 0xEA9D86AA43C6E811
void _SET_WALK_AND_TALK_STYLE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C3FF0",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_SET_WALK_AND_TALK_STYLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, int 0..9) -> FUN_1444ed520: finds task 0xdd (setter FUN_144b34870, also called by the converse helper FUN_1444d4b10) or 0xde (FUN_144b78800, also called by TASK_LEAD_AND_CONVERSE) and stores the int (+0x760 with a timestamp), else ped component +0x10c0; scripts pass 6 then build a converse struct with f_0 = 6; name words guessed"
}
```
