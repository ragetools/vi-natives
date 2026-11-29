---
ns: STATS
confidence: rage.tools exe-behaviour-medium
---
## _CHAL_DISABLE_ALL_GOALS

```c
// 0xFF8FFA4D56ABFA09
void _CHAL_DISABLE_ALL_GOALS(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CCDE80",
 "calls": 11,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "143cea9f0(bool): every goal of the challenge manager 0x1492e0468 (+0x3c count, 144fdebb0) gets +0x10 bit 3 set (true) or cleared (false); CHAL_IS_GOAL_ACTIVE reads bit 5 of the same byte; scripts set it on entering a mode (with CLEAR_PLAYER_WANTED_LEVEL, config flag 668) and clear it on leaving; sorts between CHAL_ADD_GOAL_PROGRESS_INT and CHAL_IS_GOAL_ACTIVE"
}
```
