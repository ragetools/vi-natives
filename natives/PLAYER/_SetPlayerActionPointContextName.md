---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_POINT_CONTEXT_NAME

```c
// 0x9D082B7562BFD308
void _SET_PLAYER_ACTION_POINT_CONTEXT_NAME(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045073F0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_POINT_CONTEXT_NAME",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1445116d0: on the interaction group copies a localized text (string helper of _BLIP_SET_TEXT) into command 0x146625d20 queued by FUN_1436d9160; scripts pass CREATE_LOCALIZED_TEXT, e.g. with a blip icon argument"
}
```
