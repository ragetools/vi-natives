---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_CLEANUP_SCOPE_REQUEST

```c
// 0x5DC95A285DF53D4D
void _TAG_CLEANUP_SCOPE_REQUEST(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044660A0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "SCRIPT::_TAG_CLEANUP_SCOPE_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (scope, 7-byte flags) -> 144478720 -> 142a19690(mgr, scope, flags) directly; scripts pass zeroed flags after _TAG_CLEANUP_SCOPE_ENTITIES_WITH_FILTER and before _TAG_RELEASE_GROUP; sorts between shipped _TAG_CLEANUP_SCOPE_LIST_WITH_FILTER and _TAG_CLEANUP_SCOPE_STREAMING_WITH_FILTER"
}
```
