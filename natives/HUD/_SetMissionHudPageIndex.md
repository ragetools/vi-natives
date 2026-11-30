---
ns: HUD
aliases: ["SET_MISSION_HUD_ICON"]
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_PAGE_INDEX

```c
// 0x5D7C108BC74F3DF9
void _SET_MISSION_HUD_PAGE_INDEX(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CDCA0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_PAGE_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "gated mission-HUD model setter on DAT_149e24de0 (only when +0x1bc==1 and +0x1b8==0), writes int +0x17c; one site sets it from a value compared against a stored int, mirrored to f_9C; meaning guessed"
}
```
