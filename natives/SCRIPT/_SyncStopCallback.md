---
ns: SCRIPT
aliases: ["_SYNC_STOP"]
confidence: rage.tools estimate low
---
## _SYNC_STOP_CALLBACK

```c
// 0x5D7F2C20F8505C79
void _SYNC_STOP_CALLBACK(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04465930",
 "calls": 20,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_SYNC_STOP_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "14112e780: walks the callback list 147bd7978 backwards, matches type 0x23b7c2b4 owned by the current thread (+0x348) and the given delegate (shared with _UNREGISTER_INTERACTION_*), removes and destroys it. Scripts pass this.func_X."
}
```
