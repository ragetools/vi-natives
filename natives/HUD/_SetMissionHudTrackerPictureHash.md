---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_TRACKER_PICTURE_HASH

```c
// 0xBE8B351153531D78
void _SET_MISSION_HUD_TRACKER_PICTURE_HASH(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CE0B0",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_TRACKER_PICTURE_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash): gated setter with owner 0 (FUN_1444cf030 -> 1422de700) -> FUN_142396300 writes int +0x144; scripts pass texture-like hash 0x32332D59 just before 0x2BD6 (signal level); meaning guessed"
}
```
