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
 "estimate_evidence": "FUN_144511890 sets byte +0x94c = 1 on the class-0xD5CBB7E8 action, one way; scripts call it when a minigame interaction finishes, after IS_PLAYER_CONTROL_ON on the handle"
}
```
