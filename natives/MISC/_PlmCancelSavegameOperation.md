---
ns: MISC
aliases: ["_PLAYER_REQUEST_JOB"]
confidence: rage.tools estimate low
---
## _PLM_CANCEL_SAVEGAME_OPERATION

```c
// 0x9A57564FCCB72942
BOOL _PLM_CANCEL_SAVEGAME_OPERATION(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8EA70",
 "calls": 12,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_PLM_CANCEL_SAVEGAME_OPERATION",
 "estimate_confidence": "low",
 "estimate_evidence": "(0 or 1): picks one of two job objects (0x1478b2700/0x1478b2718); unless already queued (state 1) stores the type and pushes it on a 24-entry queue under lock. Scripts call it for 0 and 1 when _0xAF10CDDE830690ED(n) is set."
}
```
