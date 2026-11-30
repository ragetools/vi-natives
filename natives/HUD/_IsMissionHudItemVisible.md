---
ns: HUD
confidence: rage.tools estimate low
---
## _IS_MISSION_HUD_ITEM_VISIBLE

```c
// 0x2500C6A2BC6DF401
BOOL _IS_MISSION_HUD_ITEM_VISIBLE();
```

## Return value

## Research
```json
{
 "rva": "0x044CC3B0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "HUD::_IS_MISSION_HUD_ITEM_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "() -> bool: 1444d1670 reads mission HUD DAT_149e24de0 byte +0x197 when +0x1bc==1 and owner +0x1b8==0 (same object as _RELEASE_MISSION_HUD); basketball script tests it with a timer before calling setter 0xE7D9(0). Field meaning guessed."
}
```
