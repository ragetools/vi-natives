---
ns: UIEVENTS
aliases: ["_STOP_ACTIVE_UI_SELECTION"]
confidence: rage.tools estimate low
---
## _STOP_EVENTS_UI_PENDING

```c
// 0x3A3FE635D3778266
void _STOP_EVENTS_UI_PENDING();
```

## Research
```json
{
 "rva": "0x044BD0B0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "UIEVENTS::_STOP_EVENTS_UI_PENDING",
 "estimate_confidence": "low",
 "estimate_evidence": "resets three sub-objects of the UI events manager (shared with EVENTS_UI_IS_PENDING), clears byte +0x385 and stamps +0x37c with a frame counter; shared.cs calls it before switching a UI list's selected index"
}
```
