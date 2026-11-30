---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_POINT_APPEARANCE

```c
// 0x476D759F624BD885
void _SET_PLAYER_ACTION_POINT_APPEARANCE(int p0, Hash p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04507350",
 "calls": 1221,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_POINT_APPEARANCE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144511820: on the interaction group (resolver shared with GET_PLAYER_GROUP) a nonzero hash queues command 0x146625cc0; called straight after _REGISTER_INTERACTION_GROUP with Hash(\"Invisible\"), 0 or style hashes, 1221 sites"
}
```
