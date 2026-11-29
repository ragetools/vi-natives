---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_SPAWN_ASYNC_WITH_CALLBACK

```c
// 0xCA5E5AA9990D1B5D
void _TAG_SPAWN_ASYNC_WITH_CALLBACK(int p0, int p1, int p2, Any* p3);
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
 "estimate": "SCRIPT::_TAG_SPAWN_ASYNC_WITH_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (name, set, options, script delegate) -> FUN_14446ea40 -> FUN_142a05f50 on the TAG registry; order CA5E < 8BA8 < B3B3 matches X_ASYNC_WITH_CALLBACK < X_ASYNC < X; the verb spawn still rests on what scripts do with the ped afterwards, no new evidence"
}
```
