---
ns: HUD
aliases: ["_SET_MISSION_HUD_ICON_VISIBLE"]
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_ITEM_DIM

```c
// 0xA3F41E9C9B19696D
void _SET_MISSION_HUD_ITEM_DIM(BOOL p0);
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
 "estimate": "HUD::_SET_MISSION_HUD_ITEM_DIM",
 "estimate_confidence": "low",
 "estimate_evidence": "(bool) -> gated mission HUD setter -> 142396910 byte +0x195, binding +0xf0; scripts set it after writing an int/hash into f_24, mirror f_20. Meaning guessed."
}
```
