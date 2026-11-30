---
ns: HUD
aliases: ["_EVENTS_UI_POST_DELAYED_MESSAGE"]
confidence: rage.tools estimate low
---
## _SHOW_DIRECTIONAL_INDICATOR

```c
// 0xE20766938C210BCF
void _SHOW_DIRECTIONAL_INDICATOR(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044CCC50",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "HUD::_SHOW_DIRECTIONAL_INDICATOR",
 "estimate_confidence": "low",
 "estimate_evidence": "(ms, hash, dirHash) -> 1444d10d0 on UI object DAT_14ab83dc8: zero args clear it; else, when a setting check passes, stores duration, hash, a sequence number and an angle mapped from dirHash (0/45/90/135/180/225/270/315). Script: (2500, hash, 0) on an anim scene."
}
```
