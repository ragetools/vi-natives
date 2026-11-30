---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_ALLOW_PLAYER_MODE_BIT_4

```c
// 0x9E147BC5472B7FB4
void _SET_ALLOW_PLAYER_MODE_BIT_4(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C12410",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_ALLOW_PLAYER_MODE_BIT_4",
 "estimate_confidence": "low",
 "estimate_evidence": "(player, BOOL): as 0xE640, bit 4 of the [+0x1068] +0x10 flag word; set to 1 with 0xC77B in func_4D2776, cleared with the others in the reset loop; meaning unknown."
}
```
