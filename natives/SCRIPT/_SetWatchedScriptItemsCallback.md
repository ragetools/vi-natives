---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SET_WATCHED_SCRIPT_ITEMS_CALLBACK

```c
// 0x50F5DDF10038C824
void _SET_WATCHED_SCRIPT_ITEMS_CALLBACK(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x029CC570",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_SET_WATCHED_SCRIPT_ITEMS_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (System.Delegate): 141825350 -> 141825390 stores the delegate in current thread +0x4b8+0xb0 (14139b230 / 1416f5f00); shared registers func_4D1A80 (which calls 4566 and 5C58 per type) next to NETWORK_SET_SCRIPT_READY_FOR_EVENTS"
}
```
