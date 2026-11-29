---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_HELP_TEXT_VISIBLE

```c
// 0x07ADF76021B07857
void _SET_MISSION_HUD_HELP_TEXT_VISIBLE(BOOL p0);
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
 "estimate": "HUD::_SET_MISSION_HUD_HELP_TEXT_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): same gated setter path -> FUN_142396990 byte +0x197, binding +0x100; script mirror f_40, set 1 after storing text in f_48 (with f_58..f_60 options); meaning guessed"
}
```
