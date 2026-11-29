---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_ITEM_STATE

```c
// 0x496DE455D1CA1F5A
void _SET_MISSION_HUD_ITEM_STATE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CDA10",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_ITEM_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int): mission-HUD gated setter chain FUN_1444cf320 -> 1422de9b0 (DAT_149e24de0, only when +0x1bc==1 and owner +0x1b8==0) -> FUN_1423967c0 writes int +0x184 of the HUD data source and notifies the UI binding (FUN_140787a40); reset FUN_142396b50 sets it to 2; scripts pass 0..3 mapped from a hash (0xB3EAAB01->2, 0xDC1235CE->1, 0x40BC8320->3) at the end of the item block after 0xF485/"
}
```
