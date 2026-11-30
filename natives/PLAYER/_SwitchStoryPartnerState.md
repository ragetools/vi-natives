---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SWITCH_STORY_PARTNER_STATE

```c
// 0xC6BE24CDE9C138D4
void _SWITCH_STORY_PARTNER_STATE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04509490",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SWITCH_STORY_PARTNER_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450f5b0: accepts 1..4 only and pushes an event carrying the value into the lock-free event queue 0x148568a78. Only call: story000 picks 1..4 in a switch next to _GET_PARTNER_PLAYER_CHARACTER_HASH."
}
```
