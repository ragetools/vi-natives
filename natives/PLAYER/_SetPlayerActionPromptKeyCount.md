---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_PROMPT_KEY_COUNT

```c
// 0x5A8ADE4B0F7A70F5
void _SET_PLAYER_ACTION_PROMPT_KEY_COUNT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04507640",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_PROMPT_KEY_COUNT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (action,int) -> FUN_144511490 cancels command type 0xfecd3795 and queues vtable 0x146625c30 {int}; callers pass 16/28; a prompt input mode, parameter unknown"
}
```
