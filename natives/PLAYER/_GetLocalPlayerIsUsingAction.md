---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_LOCAL_PLAYER_IS_USING_ACTION

```c
// 0xDFE5F354C7FB0E05
BOOL _GET_LOCAL_PLAYER_IS_USING_ACTION(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044FFD20",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_LOCAL_PLAYER_IS_USING_ACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (actionName) -> bool: FUN_144517c00 -> FUN_140494be0(player-action library DAT_14a9b3e18, hash); names 0xE7298C29 (also ended by 0xFCD4), 0x5D040C4D (the 0x9DBF target type), 0xD92ED99E, 0xCA2A4B00; scripts gate controls and follow-ups on it"
}
```
