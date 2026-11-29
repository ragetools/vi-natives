---
ns: NETWORK
confidence: rage.tools estimate low
---
## _IS_REPLICATED_OBJECT_LOCAL

```c
// 0x92C37C7C312577E2
int _IS_REPLICATED_OBJECT_LOCAL(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C14390",
 "calls": 20,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "NETWORK::_IS_REPLICATED_OBJECT_LOCAL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: stub: returns 1, argument unused; called with 0x217B and 0x3B22 on the same script object before replicated writes; between IS_POINT_IN_ANGLED_AREA and NETWORK_ARE_HANDLES_THE_SAME"
}
```
