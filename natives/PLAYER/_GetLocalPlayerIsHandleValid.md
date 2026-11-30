---
ns: PLAYER
aliases: ["_GET_LOCAL_PLAYER_INTERACTIVE_FOCUS_EXISTS"]
confidence: rage.tools estimate low
---
## _GET_LOCAL_PLAYER_IS_HANDLE_VALID

```c
// 0xC1E644041A135A95
BOOL _GET_LOCAL_PLAYER_IS_HANDLE_VALID(int p0);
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
 "estimate": "PLAYER::_GET_LOCAL_PLAYER_IS_HANDLE_VALID",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_145e53f00: id split by range into one of two pools (DAT_149e24f58/f60), true when the slot is live; ids come from 0xB25C555A(_TAG_GET_PED) and scripts release them with 0x0F47A25C(&id) only when this is true"
}
```
