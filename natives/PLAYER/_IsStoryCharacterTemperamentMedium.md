---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _IS_STORY_CHARACTER_TEMPERAMENT_MEDIUM

```c
// 0x6CCA5195C8F61FA8
BOOL _IS_STORY_CHARACTER_TEMPERAMENT_MEDIUM(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04503B80",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(character hash) -> bool: FUN_144515480 = 3 < FUN_1451ccc70(record +0x144) < 7, the band between _IS_STORY_CHARACTER_TEMPERAMENT_LOW (< 4, previous handler) and 0x80DA (> 6); scripts pass \"lucia\"; sorts after TEMPERAMENT_LOW"
}
```
