---
ns: PLAYER
aliases: ["_APPLY_RELATIONSHIP_EVENT"]
confidence: rage.tools estimate low
---
## _ADD_RELATIONSHIP_REACTION

```c
// 0x708516B9C4A33070
void _ADD_RELATIONSHIP_REACTION(int p0, int p1, Entity p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044FC1C0",
 "calls": 525,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PLAYER::_ADD_RELATIONSHIP_REACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves the player record and FUN_1428493d0 applies the event hash from the relationship config, optionally tied to the resolved ped; 525 calls as (_GET_CURRENT_PLAYER_ID(), hash, tagged ped or default)."
}
```
