---
ns: ANIMSCENE
aliases: ["IS_CUTSCENE_PLAYING"]
confidence: rage.tools estimate low
---
## _IS_CUTSCENE_PLAYING

```c
// 0x5729033625EDA6F2
BOOL _IS_CUTSCENE_PLAYING();
```

## Return value

## Research
```json
{
 "rva": "0x04BF56C0",
 "calls": 36,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "ANIMSCENE::_IS_CUTSCENE_PLAYING",
 "estimate_confidence": "low",
 "estimate_evidence": "Same precondition as the anim-scene natives (141d7b380), then a typed registry query for a scene type beside the anim-scene map; scripts hold objectives while it or IS_PLAYER_SWITCH_IN_PROGRESS is true; GTA V name with BOOL() fits the order"
}
```
