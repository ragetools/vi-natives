---
ns: HUD
aliases: ["_IS_ASSIGNED_SLOT_READY"]
confidence: rage.tools estimate low
---
## _IS_UI_TRACKED_LOCATION_READY

```c
// 0xBC8E9CF06B508AA4
BOOL _IS_UI_TRACKED_LOCATION_READY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044CC4B0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "HUD::_IS_UI_TRACKED_LOCATION_READY",
 "estimate_confidence": "low",
 "estimate_evidence": "(id) -> bool: 1444d15f0 finds record 14092eba0(id) in manager 140c1a840 (DAT_14999abd0) and returns (+0x114 & 3) == 3; the id comes from 0x8292BC7DDD7DFB5C, then 0x5733B712 reads it. Breaks soft order with 0x9083 (guess)."
}
```
