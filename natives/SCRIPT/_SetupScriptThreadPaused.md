---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SETUP_SCRIPT_THREAD_PAUSED

```c
// 0x16D61BD21189FA24
void _SETUP_SCRIPT_THREAD_PAUSED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E921F0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "SCRIPT::_SETUP_SCRIPT_THREAD_PAUSED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (thread id, bool): 141907600 validates the thread (state +0x344 not 4..7, +0x398 set), then 141907680 adds or removes the thread's 16-byte id (+0x410) with +0x420 in the hash set DAT_147bc47b8/c0; called with a launched-script handle (type_2033449D Method_1) and a byte that maps the handle's state to 2 (on) or 1 (off); same thread-keyed family as _SETUP_SCRIPT_THREAD_TAG_SCOPE (0x1"
}
```
