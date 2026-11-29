---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_PROMPT_PROCESS_HASH

```c
// 0x0F8559501E73048A
void _SET_PLAYER_ACTION_PROMPT_PROCESS_HASH(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04507910",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_PROMPT_PROCESS_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (action,hash) -> FUN_1445111e0: a nonzero hash queues command vtable 0x146625b10 {hash} on the CPlayerAction; one story call; sorts between w10 PROMPT_PRIORITY and PROMPT_PROFILE"
}
```
