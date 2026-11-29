---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _GET_STORY_CHARACTER_TEMPERAMENT_VALUE

```c
// 0xDBC5FD94E329B1B7
float _GET_STORY_CHARACTER_TEMPERAMENT_VALUE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04502060",
 "calls": 14,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(character hash) -> float: FUN_144516290 returns player-manager record +0x144 raw (0 when no record); the same float 0x6FD0 buckets into levels 0..7 through FUN_1451ccc70, whose per-level thresholds come from a tunable keyed with 0xB3D8D3F0 (\"temperament\", default 50); sorts after 0x6FD0 (rename it _GET_STORY_CHARACTER_TEMPERAMENT_LEVEL: its _GET_TIME_PERIOD_FOR_PLAYER breaks this order) and befor"
}
```
