---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_SPOT_LIGHT_ACTIVE_INDEX

```c
// 0x52D6F505B13A14A4
void _SET_SPOT_LIGHT_ACTIVE_INDEX(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04508AA0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_SPOT_LIGHT_ACTIVE_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int) -> FUN_14450fce0 -> FUN_142362630: light manager DAT_14a02d000 +0x5c = value; gamemodes passes the current record index or -1 (selection); bracket SET_SPECIAL_ABILITY_MULTIPLIER < x < _SET_SPECIAL_ABILITY_TYPE: this name breaks the listing-guess _SET_SPECIAL_ABILITY_TYPE (0x5FA523DCFF45CCC2), which this reading makes doubtful"
}
```
