---
ns: PLAYER
confidence: rage.tools estimate low
---
## _CLEAR_PLAYER_MULTIPLIER_OVERRIDE

```c
// 0x8362737567DEB4D1
void _CLEAR_PLAYER_MULTIPLIER_OVERRIDE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FD9B0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_CLEAR_PLAYER_MULTIPLIER_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player) -> FUN_14451b560: player ped (FUN_1404b0330), if thunk_FUN_144e52860 holds, component FUN_144da6540 +0x10A8 float +0xCA4 = 1.0; arcadegamesurvivor calls it at exit with GET_PLAYER_INDEX; what +0xCA4 scales is open"
}
```
