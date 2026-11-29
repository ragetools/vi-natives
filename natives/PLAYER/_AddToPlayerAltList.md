---
ns: PLAYER
confidence: rage.tools estimate low
---
## _ADD_TO_PLAYER_ALT_LIST

```c
// 0xF7C6A5E3507AB2AC
void _ADD_TO_PLAYER_ALT_LIST(int p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044FC220",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_ADD_TO_PLAYER_ALT_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, int64 key, int): local player (FUN_1404b0330) -> manager 0x1478b0768 -> FUN_1428475e0 adds (key,int) to the list at +0x108 if the key is absent (FUN_1428473e0); scripts use it when the mode field f_48 is 1 and 0xB18B otherwise, looping over items built from 0xB330F335BBABBCF7; meaning unread"
}
```
