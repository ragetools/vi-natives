---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_SCRIPT_GLOBAL_FLAG

```c
// 0xB4856771BA4C94BC
void _SET_SCRIPT_GLOBAL_FLAG(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A91170",
 "calls": 67,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_SCRIPT_GLOBAL_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "(index, bool): sets or clears bit index of the global bitset 14a922eb0 only; 67 calls in gamemodes/shared with small constants (16, 17, 29) next to ACTIVATE_GOAL_CONTEXT; consumer not read"
}
```
