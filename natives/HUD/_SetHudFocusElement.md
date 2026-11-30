---
ns: HUD
aliases: ["_SET_ISOLATED_BLIP_STYLE"]
confidence: rage.tools estimate low
---
## _SET_HUD_FOCUS_ELEMENT

```c
// 0x63FDF019F2DF4564
void _SET_HUD_FOCUS_ELEMENT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C3510",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_HUD_FOCUS_ELEMENT",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444ee230: UI singleton (shared with EVENTS_UI_*) clears +0x37c and applies FUN_1427f8140 to one hash; shared.cs uses it when a hash list holds one entry; meaning a guess"
}
```
