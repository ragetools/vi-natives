---
ns: TASK
confidence: rage.tools estimate low
---
## _BREACH_DOOR

```c
// 0x51410BD04F41FE3C
BOOL _BREACH_DOOR(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044BCC50",
 "calls": 19,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "TASK::_BREACH_DOOR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 1444f8090: door by hash (142c12ff0 -> door lookup 140686700), door entity +0x2c, its component 14106b3a0; bool 1 allocates from pool DAT_14ab56668; used inside OPEN_SEQUENCE_TASK with a null ped like a task; verb guessed"
}
```
