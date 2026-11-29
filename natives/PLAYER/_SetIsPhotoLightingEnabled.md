---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_IS_PHOTO_LIGHTING_ENABLED

```c
// 0x6FA839AEDCE7E1F0
void _SET_IS_PHOTO_LIGHTING_ENABLED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04506540",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_IS_PHOTO_LIGHTING_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> FUN_141419670 writes byte +0x58 of the DAT_14a02d000 manager whose +0x28 array holds the script lights set by 0x96E1..0xE998; gamemodes toggles it with its light/camera state; manager identity not proven"
}
```
