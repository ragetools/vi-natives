---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_STORY_CHARACTER_TEMPERAMENT_CONDITION

```c
// 0x8E7E5529D775CC9F
int _GET_STORY_CHARACTER_TEMPERAMENT_CONDITION(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04501FA0",
 "calls": 18,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_STORY_CHARACTER_TEMPERAMENT_CONDITION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (character hash) -> int: FUN_1445162f0 = player-manager record by character (FUN_141b36c20, DAT_14a94b7a8+0x150) field +0x148, 0 when no record; scripts pass jason/lucia and map 1/2/3 to icon states 6/7/5 that override the level from 0x6FD0 (which buckets the neighbouring float +0x144); noun from FUN_1451ccc70's tunable key 0xB3D8D3F0 = \"temperament\"; meaning of the int unknown; mu"
}
```
