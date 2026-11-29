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
 "estimate_evidence": "confidence:low: (player, BOOL): FUN_143c28720 -> player ped (FUN_1404b0330) -> component FUN_144da6540 (slot 0x33) -> [+0x1068] flags +0x10 bit 4; one of four sibling bits (E640 bit2, 1F25 bit3, this bit4, C77B bit1) that shared.cs toggles together per player mode (modes 0..7 keyed by hashes 0x6A29D107, 0xCBF43C6F...) with SET_PED_CONFIG_FLAG 948; meaning of the bit unknown, words only placed to s"
}
```
