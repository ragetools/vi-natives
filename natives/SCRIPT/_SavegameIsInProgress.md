---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SAVEGAME_IS_IN_PROGRESS

```c
// 0x3CFB9100DA269303
BOOL _SAVEGAME_IS_IN_PROGRESS();
```

## Return value

## Research
```json
{
 "rva": "0x04461D20",
 "calls": 4,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "SCRIPT::_SAVEGAME_IS_IN_PROGRESS",
 "estimate_confidence": "low",
 "estimate_evidence": "Returns byte +0x410 of the object vfunc +0x48 of 14aad3ce0+8 returns; shared.cs state methods return 4 while false and 3 when true; wording guessed, bracketed by the perschar/savegame natives"
}
```
