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
 "estimate_evidence": "confidence:low: (player, BOOL): FUN_143c286d0, same player component [+0x1068]+0x10 as 9E14, bit 1; set with 9E14/E640/1F25 in the shared.cs mode switch (func_4D2B7C); sorts after 9E14 and before BA66 as the address order needs; meaning unknown"
}
```
