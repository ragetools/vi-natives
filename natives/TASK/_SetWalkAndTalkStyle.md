---
ns: TASK
confidence: rage.tools estimate low
---
## _SET_WALK_AND_TALK_STYLE

```c
// 0xEA9D86AA43C6E811
void _SET_WALK_AND_TALK_STYLE(Ped p0, int p1);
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
 "estimate_evidence": "FUN_1444ed520: finds converse task 0xdd or lead task 0xde (shared with TASK_LEAD_AND_CONVERSE) and sets an int 0..9; scripts toggle 1/0 with max move blend ratio and pass 9 for player and companion"
}
```
