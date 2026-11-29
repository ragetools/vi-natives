---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_SWITCH_CHARACTER_AVAILABLE

```c
// 0x7EC277E8679C958F
void _SET_SWITCH_CHARACTER_AVAILABLE(unsigned int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04508D00",
 "calls": 11,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_SWITCH_CHARACTER_AVAILABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (character hash, bool) -> FUN_14450fba0: FUN_141b36c20 finds the character record in the player manager and writes +0x14c = bool; scripts clear it for jason and lucia, then set it for 0x0CDE8ACB(_GET_PARTNER_PLAYER_CHARACTER_HASH()) when _IS_SWITCH_PARTNER_ACTIVE is false or the partner is within 100 m; field meaning inferred; sorts _SET_SPECIAL_ABILITY_TYPE..SET_WANTED_LEVEL_DIFFI"
}
```
