---
ns: HUD
aliases: ["_SET_MISSION_HUD_HELP_TEXT_VISIBLE"]
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_ITEM_COMPLETE

```c
// 0x07ADF76021B07857
void _SET_MISSION_HUD_ITEM_COMPLETE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CD5F0",
 "calls": 14,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_ITEM_COMPLETE",
 "estimate_confidence": "low",
 "estimate_evidence": "(bool) -> same gated mission HUD setter path -> 142396990 byte +0x197, binding +0x100 (read back by 0x2500); scripts set it after storing text in f_48, mirror f_40. Meaning guessed."
}
```
