---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_PAUSE_MAP_MESSAGE

```c
// 0x839E2CE34F6E837D
void _SET_PAUSE_MAP_MESSAGE(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CE240",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_PAUSE_MAP_MESSAGE",
 "estimate_confidence": "low",
 "estimate_evidence": "copies a script string (max 0x200) into the UI source +0x330 and posts a change; scripts pass _CREATE_LOCALIZED_TEXT right after _SET_PAUSEMAP_COORDS_WITH_RADIUS"
}
```
