---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SAVEGAME_IS_PERSCHAR_DATA_VALID

```c
// 0x32F9620FEFF5CD24
BOOL _SAVEGAME_IS_PERSCHAR_DATA_VALID(Any* p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04461DC0",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_SAVEGAME_IS_PERSCHAR_DATA_VALID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&int, &int) -> bool: writes DAT_149df77c8 (cleared by 1418939e0) and a value from the player ped's component +0x2e40 (145efc840), returns the first != 0; gamemodes stores the bool and sets a flag when false; model wording kept, it sorts here"
}
```
