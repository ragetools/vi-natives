---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_ICON_VISIBLE

```c
// 0xA3F41E9C9B19696D
void _SET_MISSION_HUD_ICON_VISIBLE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CD640",
 "calls": 21,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_ICON_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): gated setter -> FUN_142396910 byte +0x195, binding +0xf0; script mirror f_20, set 1 after writing an int/hash into f_24; meaning guessed"
}
```
