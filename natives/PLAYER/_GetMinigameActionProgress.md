---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_MINIGAME_ACTION_PROGRESS

```c
// 0x1B7E4CAC5E23FB0F
float _GET_MINIGAME_ACTION_PROGRESS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04500630",
 "calls": 61,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_MINIGAME_ACTION_PROGRESS",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144516e20: current player action (type 0xD5CBB7E8) of kind 6: +0x5F8 when +0x5FC set, else progress +0x14 of the ped task +0x1F0/+0xC40 of four classes, -1 when none; scripts compare it with 0.25/0.5"
}
```
