---
ns: NETWORK
confidence: rage.tools estimate low
---
## _IS_REPLICATED_OBJECT_REGISTERED

```c
// 0x217B4D9EE3A7E6BB
int _IS_REPLICATED_OBJECT_REGISTERED(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C143E0",
 "calls": 32,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "NETWORK::_IS_REPLICATED_OBJECT_REGISTERED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: stub: returns 0, argument unused; when it is non-zero the caller runs 0xE62A (stub) on the same object; between IS_POINT_IN_ANGLED_AREA and NETWORK_ARE_HANDLES_THE_SAME"
}
```
