---
ns: MISC
confidence: rage.tools estimate low
---
## _SHOULD_USE_SAVE_SLOT

```c
// 0xAF10CDDE830690ED
BOOL _SHOULD_USE_SAVE_SLOT(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E92500",
 "calls": 13,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_SHOULD_USE_SAVE_SLOT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (slot 0/1) -> bool: FUN_143e95000 returns 0 for slot > 1, else FUN_1428bb8d0: savegame state FUN_14193b8b0 != 5 and FUN_14289eaa0(state); scripts gate _QUEUE_SAVEGAME_OPERATION and 0x9A57564F(slot) on it; between _SHOULD_USE_METRIC_WEIGHT and _STOP_SCRIPT_TIMER"
}
```
