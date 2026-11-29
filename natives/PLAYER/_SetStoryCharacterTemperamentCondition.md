---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _SET_STORY_CHARACTER_TEMPERAMENT_CONDITION

```c
// 0xB99BA0E3611EFFBB
void _SET_STORY_CHARACTER_TEMPERAMENT_CONDITION(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04508C60",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(character hash, int) -> FUN_14450fbe0: player-manager record by character (FUN_141b36c20) +0x148 = value, the field _GET_STORY_CHARACTER_TEMPERAMENT_CONDITION (0x8E7E5529D775CC9F) returns; the story script writes the new value when it changes and 0 on reset; setter order CONDITION < 0x87AE < 0x7EC2 < VALUE (0x4FA3) matches the getters' CONDITION < LEVEL < VALUE"
}
```
