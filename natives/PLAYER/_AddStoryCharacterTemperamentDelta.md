---
ns: PLAYER
aliases: ["_ADD_RELATIONSHIP_POINTS"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _ADD_STORY_CHARACTER_TEMPERAMENT_DELTA

```c
// 0x4049F64BD9922282
void _ADD_STORY_CHARACTER_TEMPERAMENT_DELTA(Player player, int amount, int extra);
```

## Parameters
* **player**:
* **amount**:
* **extra**:

## Research
```json
{
 "rva": "0x044FC170",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Resolves the player object from the index and updates a character state via a large routine sharing helpers with temperament getters; story script passes (player, f_8, f_4). | third blind reading agrees: _ADD_STORY_CHARACTER_TEMPERAMENT_CHANGE"
}
```
