---
ns: SCRIPT
aliases: ["_DISABLE_PLAYER_TARGETING"]
confidence: rage.tools estimate low
---
## _DISPATCH_TOGGLE_TO_LISTENERS

```c
// 0x3F7352F891FCAF8B
void _DISPATCH_TOGGLE_TO_LISTENERS(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CDA780",
 "calls": 14,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_DISPATCH_TOGGLE_TO_LISTENERS",
 "estimate_confidence": "low",
 "estimate_evidence": "(bool): 0x1441f9e90 finds the system keyed 0xC13AB22C and calls vfunc +8 (bool, 0) on each listener; scripts pass 1, clubheli passes 1 for Jason and 0 otherwise; sorts after DECOR_REMOVE; meaning of the system unknown"
}
```
