---
ns: HUD
aliases: ["_SET_DISPLAY_CONTEXT_STATE"]
confidence: rage.tools estimate low
---
## _SET_CUSTOM_MP_HUD_COLOR

```c
// 0x4CEC6D72819958AA
void _SET_CUSTOM_MP_HUD_COLOR(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C2CA0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_CUSTOM_MP_HUD_COLOR",
 "estimate_confidence": "low",
 "estimate_evidence": "Calls vfunc +0x68 of the UI object at 149e24da0, sibling of 0x9477 (+0x70); scripts pass a GUID hash or id when a flag is set; meaning a guess"
}
```
