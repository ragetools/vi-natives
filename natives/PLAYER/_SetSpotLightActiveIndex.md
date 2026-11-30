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
 "estimate_evidence": "light manager DAT_14a02d000 +0x5c = value (the same manager as the 0x90-byte light records); gamemodes passes the selected record index or -1"
}
```
