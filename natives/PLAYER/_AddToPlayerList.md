---
ns: PLAYER
confidence: rage.tools estimate low
---
## _ADD_TO_PLAYER_LIST

```c
// 0xB18B4F1089F9F7DD
void _ADD_TO_PLAYER_LIST(int p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044FC270",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_ADD_TO_PLAYER_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, int64 key, int): same path as 0xF7C6 but list +0xF8 (FUN_1428473b0); mode-0 branch of the same script loop; meaning unread"
}
```
