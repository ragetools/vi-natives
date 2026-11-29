---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _IS_STORY_CHARACTER_TEMPERAMENT_LOW

```c
// 0x4C95611645602345
BOOL _IS_STORY_CHARACTER_TEMPERAMENT_LOW(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04503B20",
 "calls": 15,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(character hash) -> bool: FUN_1445154d0 = FUN_1451ccc70(record +0x144) < 4 for that character's player-manager record, i.e. the level 0x6FD0 returns is below 4 (false when no record); same float as 0xDBC5, levels thresholded by the \"temperament\" (0xB3D8D3F0) tunable; IS_ST.. between IS_SPECIAL_ABILITY_ENABLED and _IS_SWITCH_PARTNER_ACTIVE"
}
```
