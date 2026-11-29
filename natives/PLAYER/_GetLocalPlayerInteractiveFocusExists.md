---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_LOCAL_PLAYER_INTERACTIVE_FOCUS_EXISTS

```c
// 0xC1E644041A135A95
BOOL _GET_LOCAL_PLAYER_INTERACTIVE_FOCUS_EXISTS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044FFDE0",
 "calls": 165,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_LOCAL_PLAYER_INTERACTIVE_FOCUS_EXISTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id) -> bool: FUN_145e53f00 checks the id's slot is live in pool DAT_149e24f58/f60; the ids come from 0xB25C555A / 0x2C9D7421 and are released by the shipped _UNREGISTER_INTERACTIVE_FOCUS (0x0F47A25C), so the noun now follows that family; GET_LOCAL_PLAYER_ prefix is only held by the bracket (after GET_LOCAL_PLAYER_GAMEPAD_AIM_STATE)"
}
```
