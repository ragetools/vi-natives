---
ns: PLAYER
confidence: rage.tools estimate low
---
## RESET_WANTED_LEVEL_HIDDEN_ESCAPE_TIME

```c
// 0xDAAF288E4A0E2383
void RESET_WANTED_LEVEL_HIDDEN_ESCAPE_TIME(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04505E70",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::RESET_WANTED_LEVEL_HIDDEN_ESCAPE_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player) -> FUN_144512d80 writes player-info (FUN_144da6540) +0xc0c back to the tuning default DAT_14a9ad988 (the value the player-info constructor FUN_142838450 stores); the GTA V name (Player) is the only untaken list reset of a player value between RESET_P and SET_AI_P; that the field is the hidden escape time is not shown"
}
```
