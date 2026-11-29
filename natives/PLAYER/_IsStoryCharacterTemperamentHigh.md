---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _IS_STORY_CHARACTER_TEMPERAMENT_HIGH

```c
// 0x80DAB6C990766F75
BOOL _IS_STORY_CHARACTER_TEMPERAMENT_HIGH(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04503AC0",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(character hash) -> bool: FUN_144515500 = FUN_1451ccc70(record +0x144) > 6 for the player-manager record FUN_141b36c20 finds; same level and record as the shipped _IS_STORY_CHARACTER_TEMPERAMENT_LOW (< 4, next handler) and 0x6CCA (4..6), so the three split the level as HIGH < LOW < MEDIUM in name and handler order; scripts pass \"jason\"/\"lucia\""
}
```
