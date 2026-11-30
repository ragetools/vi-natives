---
ns: MISC
aliases: ["_PLAYER_SWITCH_TO_PERSCHAR"]
confidence: rage.tools estimate low
---
## _PLM_QUEUE_SAVEGAME_OPERATION_WITH_PARAM

```c
// 0x067CE418333A1B8A
BOOL _PLM_QUEUE_SAVEGAME_OPERATION_WITH_PARAM(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8EAD0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_PLM_QUEUE_SAVEGAME_OPERATION_WITH_PARAM",
 "estimate_confidence": "low",
 "estimate_evidence": "slot>1 refused; fills record 0x1478b2730/48 (+0x10 slot, +0x14 value) and pushes it on the 24-entry op queue 0x1478ccca0 shared with 0x25B9 (script-dump QUEUE_SAVEGAME_OPERATION, which sorts outside the window); scripts pass 0/1 and a value"
}
```
