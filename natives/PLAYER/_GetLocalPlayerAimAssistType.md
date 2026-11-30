---
ns: PLAYER
aliases: ["GET_IS_USING_ALTERNATE_HANDBRAKE"]
confidence: rage.tools estimate low
---
## _GET_LOCAL_PLAYER_AIM_ASSIST_TYPE

```c
// 0x9914C97A3B571487
int _GET_LOCAL_PLAYER_AIM_ASSIST_TYPE();
```

## Return value

## Research
```json
{
 "rva": "0x044FFAA0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_LOCAL_PLAYER_AIM_ASSIST_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144517d20 returns +0x8 of the same settings struct; read together with 0xECFE and the two aim-state natives into one control-settings record"
}
```
