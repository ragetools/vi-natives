---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_ARE_SCOPE_REQUESTS_COMPLETE

```c
// 0xCF9EA4775A01F6EF
BOOL _TAG_ARE_SCOPE_REQUESTS_COMPLETE(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04465C70",
 "calls": 2926,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_ARE_SCOPE_REQUESTS_COMPLETE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 1413d74b0 -> 142a1c3d0(mgr, ctx, scope, bool) walks the scope's entries via 1429995f0 with callback 142a1c670 and returns a byte; scripts poll it beside ACTIVATE/FLUSH; what the callback tests was not settled; unchanged"
}
```
