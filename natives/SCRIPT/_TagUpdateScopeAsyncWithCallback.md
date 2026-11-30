---
ns: SCRIPT
aliases: ["_TAG_SPAWN_ASYNC_WITH_CALLBACK"]
confidence: rage.tools estimate low
---
## _TAG_UPDATE_SCOPE_ASYNC_WITH_CALLBACK

```c
// 0xCA5E5AA9990D1B5D
void _TAG_UPDATE_SCOPE_ASYNC_WITH_CALLBACK(int p0, int p1, int p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04468700",
 "calls": 268,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "SCRIPT::_TAG_UPDATE_SCOPE_ASYNC_WITH_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "(tag, scope hash e.g. carescape/gym, option bytes, script delegate) -> 14446ea40 wraps the delegate -> 142a05f50 on the tag registry; scripts read _TAG_GET_PERSCHAR_PED of the same tag right after; callback twin of 8BA8/B3B3 (X_ASYNC_WITH_CALLBACK < X_ASYNC < X)"
}
```
