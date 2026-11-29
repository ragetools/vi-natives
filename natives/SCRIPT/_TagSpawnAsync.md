---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_SPAWN_ASYNC

```c
// 0x8BA8C1C246006184
Any _TAG_SPAWN_ASYNC(unsigned int p0, unsigned int p1, int p2, Any p3, int p4);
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
 "estimate": "SCRIPT::_TAG_SPAWN_ASYNC",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (name, set, options, p, call-site id) -> FUN_14446da20 returns a 64-bit awaitable that scripts Task.WhenAll; same registry and order as CA5E/B3B3; verb unchanged from the first pass, no new evidence"
}
```
