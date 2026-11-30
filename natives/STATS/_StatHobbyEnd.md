---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_HOBBY_END

```c
// 0x9B600506AF390D26
void _STAT_HOBBY_END(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04463B00",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STATS::_STAT_HOBBY_END",
 "estimate_confidence": "low",
 "estimate_evidence": "Posts one-int stats event 0xcc via 143333f60 to the stats event queue; caller passes func_2562CA(this.f_30) on exit next to REMOVE_BLIP and DEACTIVATE_GOAL_CONTEXT; pairs with 0x85681B14 (0xcb) start."
}
```
