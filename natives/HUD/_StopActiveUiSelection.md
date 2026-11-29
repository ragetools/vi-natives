---
ns: HUD
confidence: rage.tools estimate low
---
## _STOP_ACTIVE_UI_SELECTION

```c
// 0x3A3FE635D3778266
void _STOP_ACTIVE_UI_SELECTION();
```

## Research
```json
{
 "rva": "0x044BD0B0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "HUD::_STOP_ACTIVE_UI_SELECTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 0/0; 1444f7af0: thunk 144ec8b60, 1422d3350 (UI object), 1423911e0; shared calls it before switching a UI list's selected index p0->f_48; purpose unread; sorts after 0x0261F9CB4CC307DC and before 0x559F02CA6A239557"
}
```
