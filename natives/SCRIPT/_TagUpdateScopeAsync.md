---
ns: SCRIPT
aliases: ["_TAG_SPAWN_ASYNC"]
confidence: rage.tools estimate low
---
## _TAG_UPDATE_SCOPE_ASYNC

```c
// 0x8BA8C1C246006184
Any _TAG_UPDATE_SCOPE_ASYNC(Hash p0, Hash p1, int p2, Any p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x044687D0",
 "calls": 228,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_UPDATE_SCOPE_ASYNC",
 "estimate_confidence": "low",
 "estimate_evidence": "(tag, scope, options, p, typeof(T).TypeHandle) -> 14446da20 returns a 64-bit awaitable; same tag registry path (142a05900) as B3B3/CA5E; scripts wrap it in helpers and await the result; verb UPDATE_SCOPE is a guess fitted to the sort order"
}
```
