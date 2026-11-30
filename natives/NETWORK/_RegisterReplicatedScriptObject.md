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
 "estimate_evidence": "Uses only cells 3 and 4: looks up a runtime type by handle (TLS+0x1478) and builds an async Task it returns (awaited by the caller); caller passes a combined hash of its struct and typeof(...). Purpose not identified."
}
```
