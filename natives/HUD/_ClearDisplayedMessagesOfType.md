---
ns: HUD
confidence: rage.tools estimate low
---
## _CLEAR_DISPLAYED_MESSAGES_OF_TYPE

```c
// 0xD462AAF772414BFB
void _CLEAR_DISPLAYED_MESSAGES_OF_TYPE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044BD000",
 "calls": 41,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_CLEAR_DISPLAYED_MESSAGES_OF_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "bracket,confidence:low: FUN_1444f7b90(type) queues command 3 with the type into DAT_149e249b0+0x1418 (FUN_145ea7cf0); DAT_149e249b0 is the typed UI-message manager that 0x333B (status) and 0x028F (cancel one) also use; scripts call it with 4 after clearing objectives (UILOG_CLEAR_CACHED_OBJECTIVE); noun a guess"
}
```
