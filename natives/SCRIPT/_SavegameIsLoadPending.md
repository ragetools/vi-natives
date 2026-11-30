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
 "estimate_evidence": "Returns global 149df77c0, set by a load state machine (142afe850); bankheistfinale and shared skip player-character checks and the 0x32F9 query while it is set; wording guessed"
}
```
