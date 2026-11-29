---
ns: NETWORK
confidence: rage.tools estimate low
---
## _NETWORK_UNREGISTER_REPLICATED_OBJECT

```c
// 0xE62A9E552D9C4407
void _NETWORK_UNREGISTER_REPLICATED_OBJECT(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C180E0",
 "calls": 16,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "NETWORK::_NETWORK_UNREGISTER_REPLICATED_OBJECT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: stub: empty handler, 1 cell; called only when 0x217B (stub returning 0) reports the script object registered; follows NETWORK_TRY_ACCESS_TUNABLE_INT_HASH"
}
```
