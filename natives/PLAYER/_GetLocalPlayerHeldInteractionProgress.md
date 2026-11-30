---
ns: PLAYER
aliases: ["_GET_LOCAL_PLAYER_INTERACTION_PROGRESS"]
confidence: rage.tools estimate low
---
## _GET_LOCAL_PLAYER_HELD_INTERACTION_PROGRESS

```c
// 0x78981250A8645F75
float _GET_LOCAL_PLAYER_HELD_INTERACTION_PROGRESS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044FFBA0",
 "calls": 236,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_LOCAL_PLAYER_HELD_INTERACTION_PROGRESS",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144516f10: object of class 0xD5CBB7E8; -1 unless state +0x28 == 3, then +0x5F8 if +0x5FC set, else component 0xD4472091 +0x14; 234 script sites test it <= 0.0 alongside a state field"
}
```
