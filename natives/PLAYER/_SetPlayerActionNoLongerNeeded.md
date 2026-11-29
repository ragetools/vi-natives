---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_NO_LONGER_NEEDED

```c
// 0xF4E59044312A85F6
void _SET_PLAYER_ACTION_NO_LONGER_NEEDED(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x045072B0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_NO_LONGER_NEEDED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (action) -> FUN_144511890: CPlayerAction +0x94c = 1, one way; scripts call it at cleanup after the validity check 0xBF3072E0CFFAE89E"
}
```
