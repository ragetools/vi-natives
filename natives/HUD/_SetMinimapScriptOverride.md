---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MINIMAP_SCRIPT_OVERRIDE

```c
// 0xC153EA3E71DE8BD8
void _SET_MINIMAP_SCRIPT_OVERRIDE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C2870",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MINIMAP_SCRIPT_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "Broadcasts message type 4 with the bool to every listener in the list at 149e24ba0; shared.cs sets a member flag and calls it with 1, clears it and calls with 0; subject is a guess"
}
```
