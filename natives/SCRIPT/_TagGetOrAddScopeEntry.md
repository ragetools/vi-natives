---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_GET_OR_ADD_SCOPE_ENTRY

```c
// 0x71F7D7BC499601A7
BOOL _TAG_GET_OR_ADD_SCOPE_ENTRY(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04466EE0",
 "calls": 238,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_GET_OR_ADD_SCOPE_ENTRY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 144474d60 -> 142a05f80(mgr, &index, tag, scope, 7-byte flags) returns index != -1; takes the ACTIVATE flag struct; unchanged"
}
```
