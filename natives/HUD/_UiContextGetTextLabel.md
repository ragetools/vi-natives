---
ns: HUD
aliases: ["_TRY_GET_LOCATION_ZONE_DISPLAY_INFO"]
confidence: rage.tools estimate low
---
## _UI_CONTEXT_GET_TEXT_LABEL

```c
// 0xBA435D08165B8026
BOOL _UI_CONTEXT_GET_TEXT_LABEL(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x0450A250",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "HUD::_UI_CONTEXT_GET_TEXT_LABEL",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450d6e0: map 1 of DAT_149e24e78 entry, then a 0x290-stride variant table, copies a 4-cell struct; scripts try variant 0xAD99(id) then 0 and use it next to text labels."
}
```
