---
ns: PLAYER
aliases: ["_SET_DISABLE_PLAYER_INTERACTIONS"]
confidence: rage.tools estimate low
---
## _SET_INTERACTION_LOCK_ON_ENABLED

```c
// 0x34F56E76DC3AA7C8
void _SET_INTERACTION_LOCK_ON_ENABLED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x045063F0",
 "calls": 11,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_INTERACTION_LOCK_ON_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "(bool): writes +0x415 of the player controller object 0x14a9ec5b0+0x18 and sets timed flag 14 on the local player ped component; scripts set 1 beside SET_PED_USING_ACTION_MODE and config flag 535"
}
```
