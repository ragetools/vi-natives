---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_PROMPT_IS_HOLD_MODE

```c
// 0xF634C00BC3BB6355
void _SET_PLAYER_ACTION_PROMPT_IS_HOLD_MODE(int p0, int p1);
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
 "estimate": "PLAYER::_SET_PLAYER_ACTION_PROMPT_IS_HOLD_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (action,ms) -> FUN_144511510 cancels command type 0x9ae074ff (FUN_141cbe320) then queues vtable 0x146625c00 {int}; callers pass 500..5000 right after adding the action; one of four mutually replacing prompt input modes (0xF634, 0x5A8A, 0xD5BE, 0x8858)"
}
```
