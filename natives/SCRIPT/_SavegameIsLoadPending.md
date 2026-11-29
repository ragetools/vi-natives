---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SAVEGAME_IS_LOAD_PENDING

```c
// 0x91C7DC428878E14F
BOOL _SAVEGAME_IS_LOAD_PENDING();
```

## Return value

## Research
```json
{
 "rva": "0x04461D70",
 "calls": 4,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "SCRIPT::_SAVEGAME_IS_LOAD_PENDING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: returns DAT_149df77c0, set to 1 by state machine 142afe850 (states +0x7c 2/3) and read by 1406ae8c0; scripts skip player-character checks while it is set; words invented"
}
```
