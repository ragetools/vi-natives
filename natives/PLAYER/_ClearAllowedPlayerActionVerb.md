---
ns: PLAYER
aliases: ["_CLEAR_PLAYER_ACTION_TYPE_ENTRY"]
confidence: rage.tools estimate low
---
## _CLEAR_ALLOWED_PLAYER_ACTION_VERB

```c
// 0x110A18B434463D0D
void _CLEAR_ALLOWED_PLAYER_ACTION_VERB(Hash p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FD040",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_CLEAR_ALLOWED_PLAYER_ACTION_VERB",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash): removes the hash from the player-action library DAT_14a9b3e18 map +0x7C98 (count +0x7CA8), the map 0xF445 (estimated _SET_ALLOW_PLAYER_ACTION_VERB) adds to; scripts pass 0x705A67CF when an activity ends"
}
```
