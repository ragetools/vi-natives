---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_PROMPT_KIND_BLOCKED

```c
// 0x35C0E668B47569B5
void _SET_PLAYER_ACTION_PROMPT_KIND_BLOCKED(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04507760",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_PROMPT_KIND_BLOCKED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1445112e0 sets bit index in the interaction-library bitset (DAT_14a9b3e18 +0x1adc); callers pass 0, 1 and 2, once beside SET_PED_CONFIG_FLAG 519"
}
```
