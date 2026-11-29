---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_STATUS_OF_SAVE_REQUEST

```c
// 0x51BF6DDF6E7237B1
int _GET_STATUS_OF_SAVE_REQUEST(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E87CA0",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_STATUS_OF_SAVE_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (slot 0/1) -> int: 1457e0a50 returns status dword 0x1478b2738 (slot 0) or 0x1478b2750 (slot 1), 2 for other slots; the request is started by 0x067CE418333A1B8A(slot, value) (1428bb900: refuses while status==1, stores +0x10/+0x14, queues it on the 24-entry ring 0x1478ccc80 that the neighbouring _GET_STATUS_OF_SAVEGAME_OPERATION family also uses); scripts wait while it ==1; the noun "
}
```
