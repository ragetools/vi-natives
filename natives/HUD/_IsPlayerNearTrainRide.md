---
ns: HUD
confidence: rage.tools estimate low
---
## _IS_PLAYER_NEAR_TRAIN_RIDE

```c
// 0x29F5E41241BF2B67
BOOL _IS_PLAYER_NEAR_TRAIN_RIDE();
```

## Return value

## Research
```json
{
 "rva": "0x04A97B60",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "HUD::_IS_PLAYER_NEAR_TRAIN_RIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: 144a97e70 takes the same 0x9060820D record, its vehicle (140e93e80) must be a train (+0xFA 12..14), measures it against the player position DAT_14a4b9c50+0xe0 and switches on a state +0x240 (0..5); discoverables treats true like states 6/7; guessed"
}
```
