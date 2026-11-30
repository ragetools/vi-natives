---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_ALLOW_PLAYER_MODE_FLAG_1

```c
// 0xC77B034AD5AFFB48
void _SET_ALLOW_PLAYER_MODE_FLAG_1(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C12460",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_ALLOW_PLAYER_MODE_FLAG_1",
 "estimate_confidence": "low",
 "estimate_evidence": "(player, BOOL): as 0xE640, bit 1 of the [+0x1068] +0x10 flag word; set to 1 with 0x9E14 in func_4D2776 and to 0 in the reset loop; sorts after 0x9E14; meaning unknown."
}
```
