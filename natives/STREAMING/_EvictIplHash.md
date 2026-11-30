---
ns: STREAMING
aliases: ["ENABLE_SCRIPT_BRAIN_SET"]
confidence: rage.tools estimate low
---
## _EVICT_IPL_HASH

```c
// 0x34C4F8991623E404
void _EVICT_IPL_HASH(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04468CD0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STREAMING::_EVICT_IPL_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "14446bbf0 looks the key up in the hash set 149df7930 shared with REQUEST_IPL_HASH internals, clears the entry's pending flag and queues (key, 0) on list 149df7990; native.cs wraps it right after REMOVE_IPL_HASH; verb is a guess"
}
```
