---
ns: HUD
confidence: rage.tools estimate low
---
## _GET_PLAYER_TRAIN_RIDE_STATE

```c
// 0x9816D9FFE7914407
unsigned int _GET_PLAYER_TRAIN_RIDE_STATE();
```

## Return value

## Research
```json
{
 "rva": "0x04A97B10",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "HUD::_GET_PLAYER_TRAIN_RIDE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> int 0..7: 142866920 walks the class 0x9060820D records of the player (DAT_14a4b9c50 +0x104/+0x105/+0x106) and returns a state; discoverables hides its prompts for 6 and 7 and checks a script area for 1..4; no bracket; noun from 0x29F5 (train check), guessed"
}
```
