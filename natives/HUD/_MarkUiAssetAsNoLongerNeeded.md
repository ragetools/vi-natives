---
ns: HUD
confidence: rage.tools estimate low
---
## _MARK_UI_ASSET_AS_NO_LONGER_NEEDED

```c
// 0x22A0B8AD97FCFB23
void _MARK_UI_ASSET_AS_NO_LONGER_NEEDED(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C1270",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_MARK_UI_ASSET_AS_NO_LONGER_NEEDED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f2ee0(object): FUN_1444f2f30 looks it up in the UI map DAT_149e24760/908/910, then the script handler (FUN_140a54d90) vfunc +0xa8 releases script resource type 7 with its id; arcade games and a drug trip call it on finish; MARK_ assumes the TXD release at 0x44c1220 is MARK_STREAMED_TXD_AS_NO_LONGER_NEEDED, the only spelling that sorts there"
}
```
