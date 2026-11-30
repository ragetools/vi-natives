---
ns: PLAYER
aliases: ["_SET_BLOCK_PLAYER_CLIMBING"]
confidence: rage.tools estimate low
---
## _SET_ALLOW_PLAYER_MODE_BIT_2

```c
// 0xE6402D985973A366
void _SET_ALLOW_PLAYER_MODE_BIT_2(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C12370",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_ALLOW_PLAYER_MODE_BIT_2",
 "estimate_confidence": "low",
 "estimate_evidence": "(player, BOOL): local player only (1404b0330), comp 144da6540 slot 0x33 -> [+0x1068] flags +0x10 bit 2 = BOOL. Set with 0xC77B (bit 1), 0x1F25 (bit 3), 0x9E14 (bit 4) in shared.cs mode switches; the flag's meaning is unknown."
}
```
