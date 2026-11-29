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
 "estimate_evidence": "confidence:low: () -> bool: 1444d1670 reads mission HUD DAT_149e24de0 byte +0x197 (model +0x18f, binding +0x98, the flag 0xE7D98FE45D1F8AA9 sets) when the HUD is in mode 1/0; one site gates a timer check on it"
}
```
