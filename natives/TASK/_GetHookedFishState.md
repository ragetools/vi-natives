---
ns: TASK
confidence: rage.tools estimate low
---
## _GET_HOOKED_FISH_STATE

```c
// 0xC0DFB7B3685F237B
BOOL _GET_HOOKED_FISH_STATE(Ped p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044BE730",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "TASK::_GET_HOOKED_FISH_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f61e0: ped fishing task 0x1bb (same lookup as _GET_FISHING_REEL_INPUT), writes task+0x3cc to the out int and returns whether the task runs; only hightechfishing calls it."
}
```
