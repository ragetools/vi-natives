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
 "estimate_evidence": "confidence:low: player action -> float: if type +0x28 == 6, +0x5F8 when +0x5FC set, else the progress +0x14 of the ped task at +0x1F0 +0xC40 when it is one of four classes (0x6CA37987, 0x79CC6B8C, 0x4DB25B44, 0x2BA70C4B), else -1; type-3 twin is 0x78981250A8645F75, generic dispatcher 0xBF38; \"minigame\" is a guess"
}
```
