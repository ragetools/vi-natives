---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SYNC_GET_DATA_BY_HASH

```c
// 0x9C2D28FB1F9C1F71
BOOL _SYNC_GET_DATA_BY_HASH(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04465620",
 "calls": 13,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_SYNC_GET_DATA_BY_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, &out) -> 14447b0c0: 142b241f0 lookup, copies record +0x20/+0x28 via 141079700 and two more fields to out; returns found; nothing names the subsystem; prefix only satisfies SUBMIT_SCRIPT_EVENT..TAG_ACTIVATE_SCOPE_WITH_FILTER"
}
```
