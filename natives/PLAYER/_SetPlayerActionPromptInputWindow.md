---
ns: PLAYER
aliases: ["_SET_PLAYER_ACTION_PROMPT_IS_HOLD_MODE"]
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_PROMPT_INPUT_WINDOW

```c
// 0xF634C00BC3BB6355
void _SET_PLAYER_ACTION_PROMPT_INPUT_WINDOW(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045075A0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_PROMPT_INPUT_WINDOW",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144511510 cancels option type 0x9ae074ff (FUN_141cbe320) and queues a one-int command on the action; scripts pass 500 or 5000 right after creating the interaction"
}
```
