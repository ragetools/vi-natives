---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SET_PROGRAM_GUID_FOR_THREAD

```c
// 0x2387008DF9672C78
void _SET_PROGRAM_GUID_FOR_THREAD(int p0, Entity p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03E912E0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "SCRIPT::_SET_PROGRAM_GUID_FOR_THREAD",
 "estimate_confidence": "low",
 "estimate_evidence": "1454bfed0 maps the id to a script thread; unless its state +0x344 is 4..7, stores the 16-byte guid at thread +0x410 and the int at +0x420 once (+0x398 latch) and notifies a manager; gamemodes passes a program handle"
}
```
