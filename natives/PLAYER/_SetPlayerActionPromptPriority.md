---
ns: PLAYER
aliases: ["_SET_INTERACTION_PRIORITY"]
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_PROMPT_PRIORITY

```c
// 0xD4F9C2B334B25C21
void _SET_PLAYER_ACTION_PROMPT_PRIORITY(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045078C0",
 "calls": 104,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_PROMPT_PRIORITY",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1420f4870 queues command 0x146625c60 {int} on the class-0xD5CBB7E8 action; scripts pass 1, 10 or i+5 across sibling interactions, an ordering value"
}
```
