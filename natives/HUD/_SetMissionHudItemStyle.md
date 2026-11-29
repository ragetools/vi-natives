---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_ITEM_STYLE

```c
// 0x47BEEDF1889C9B01
void _SET_MISSION_HUD_ITEM_STYLE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CDA60",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_ITEM_STYLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int): same gated setter path -> FUN_142396640 writes int +0x17c; scripts pass (flag ? 2 : 0) in the item block right after 0xF485 (item icon) and before 0xE7D9(1) (item visible); meaning guessed"
}
```
