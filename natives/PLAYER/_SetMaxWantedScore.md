---
ns: PLAYER
aliases: ["_SET_MAX_WANTED_LEVEL_2"]
confidence: rage.tools exe-behaviour
---
## _SET_MAX_WANTED_SCORE

```c
// 0xEA51341D15921F32
void _SET_MAX_WANTED_SCORE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E90BC0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(score) -> void: 14599c200 stores the score in 0x14a0206c8 (read by 1409af480) and the level it maps to (1409b1490) in 0x14a0206cc; a negative value restores the default 0x149e44cbc, the value SET_MAX_WANTED_LEVEL's core 14582f080 uses for level 6; scripts call SET_MAX_WANTED_LEVEL(5) then this(17010), and (6) then (20000); score is the word of GET_WANTED_SCORE"
}
```
