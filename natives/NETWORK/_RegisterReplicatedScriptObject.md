---
ns: NETWORK
confidence: rage.tools estimate low
---
## _REGISTER_REPLICATED_SCRIPT_OBJECT

```c
// 0xDD0A6164C4CC9BD9
Any _REGISTER_REPLICATED_SCRIPT_OBJECT(Any p0, Any p1, Any p2, Any p3, int p4);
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
 "rva": "0x04C161B0",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "NETWORK::_REGISTER_REPLICATED_SCRIPT_OBJECT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (script object, hash, ?, ?, 30570) -> Task; the handler only uses cells 3 and 4 (a runtime type lookup through TLS+0x1478 by id 30570) to build the returned Task; the caller hashes the object's type with the script hash, awaits the Task, then calls 0x217B (registered?) and 0xB844; sorts before RELEASE_ (0x5B9D)"
}
```
