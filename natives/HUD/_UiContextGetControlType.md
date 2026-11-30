---
ns: HUD
aliases: ["_TRY_GET_LOCATION_TYPE"]
confidence: rage.tools estimate low
---
## _UI_CONTEXT_GET_CONTROL_TYPE

```c
// 0xCD925ECB4523357F
BOOL _UI_CONTEXT_GET_CONTROL_TYPE(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0450A1F0",
 "calls": 14,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "HUD::_UI_CONTEXT_GET_CONTROL_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450d930: map 1 of DAT_149e24e78 (+0x10/+0x18, 0x490 groups, 0x48 entries), out = byte +0x18 of the entry; scripts switch on the value (case 12, ==1); ids from 0xFDE509DAE3D96C66."
}
```
