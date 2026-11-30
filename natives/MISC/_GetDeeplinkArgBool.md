---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_DEEPLINK_ARG_BOOL

```c
// 0x9887ABBBBA8F8913
BOOL _GET_DEEPLINK_ARG_BOOL(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD1340",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_DEEPLINK_ARG_BOOL",
 "estimate_confidence": "low",
 "estimate_evidence": "143ce2eb0: if the launch-argument manager (14154c9a0) holds the key (141dfa490), lower-cases its text and parses true/yes/1 vs false/no/0 into *out; returns found. shared.cs tries it in a chain of typed argument getters."
}
```
