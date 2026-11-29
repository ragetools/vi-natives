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
 "estimate_evidence": "confidence:low: (script id, guid, int) -> void: 1454bfed0 maps the id to a thread id; unless the thread state +0x344 is 4..7, 1429d5f30 stores the 16-byte guid at thread +0x410 and the int at +0x420 once (+0x398), the value _GET_SCRIPT_THREAD_GUID returns, then 141fc5e00 notifies DAT_14a922f78; gamemodes passes a launched script, a stored guid and an int, then 0x16D6; sorts after _SET_POOL_TABLE_E"
}
```
