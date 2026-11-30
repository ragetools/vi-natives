---
ns: PLAYER
aliases: ["_SET_BLOCK_PLAYER_CROUCHING"]
confidence: rage.tools estimate low
---
## _SET_ALLOW_PLAYER_MODE_BIT_3

```c
// 0x1F25C3E7BBDD3228
void _SET_ALLOW_PLAYER_MODE_BIT_3(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C123C0",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_ALLOW_PLAYER_MODE_BIT_3",
 "estimate_confidence": "low",
 "estimate_evidence": "(player, BOOL): as 0xE640, bit 3 of the same [+0x1068] +0x10 flag word of the local player; always 0 in the shared.cs mode switches beside 0xE640/0x9E14/0xC77B; meaning unknown."
}
```
