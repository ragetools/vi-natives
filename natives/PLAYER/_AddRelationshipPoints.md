---
ns: PLAYER
confidence: rage.tools estimate low
---
## _ADD_RELATIONSHIP_POINTS

```c
// 0x4049F64BD9922282
void _ADD_RELATIONSHIP_POINTS(int p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044FC170",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_ADD_RELATIONSHIP_POINTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player id, hash, float): player-manager record (FUN_141b36c20, DAT_14a94b7a8) -> FUN_142848550: relationship config at +0x140, compares the record's +0x144 level with the partner (+0x138), looks the hash up (FUN_142848630) and applies the scaled amount; called for _GET_PLAYER_ID_FROM_PLAYER_CHARACTER_HASH(_GET_PARTNER_PLAYER_CHARACTER_HASH()); sorts after _ADD_RELATIONSHIP_EVENT"
}
```
