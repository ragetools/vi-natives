---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _SET_STORY_CHARACTER_TEMPERAMENT_VALUE

```c
// 0x4FA3A918D3A62600
void _SET_STORY_CHARACTER_TEMPERAMENT_VALUE(unsigned int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04508D50",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(character hash, float) -> FUN_14450fb70: player-manager record +0x144 = value, the float _GET_STORY_CHARACTER_TEMPERAMENT_VALUE (0xDBC5FD94E329B1B7) returns; a story script reads both characters with 0xDBC5 and copies the lower value onto the other; implies 0x7EC277E8679C958F (+0x14c, wave3 low _SET_SWITCH_CHARACTER_AVAILABLE) sorts before it, so it is a STORY_CHARACTER_ name too"
}
```
