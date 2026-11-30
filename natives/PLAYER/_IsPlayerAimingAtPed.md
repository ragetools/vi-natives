---
ns: PLAYER
aliases: ["_IS_PLAYER_FOCUSING_ON_PED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_PLAYER_AIMING_AT_PED

```c
// 0x6261B91049114534
BOOL _IS_PLAYER_AIMING_AT_PED(Ped p0, Player player);
```

## Parameters
* **p0**:
* **player**:

## Return value

## Research
```json
{
 "rva": "0x04BD1FF0",
 "calls": 142,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Resolves the player's ped, checks armed state and aim cam active, then a view-direction score toward the ped above 0. Scripts pass GET_PLAYER_INDEX before conversations. | third blind reading agrees: _IS_PLAYER_AIMING_AT_PED"
}
```
