---
ns: SCRIPT
aliases: ["_NETWORK_UNREGISTER_REPLICATED_OBJECT"]
confidence: rage.tools estimate low
---
## _RELEASE_SCRIPT_HANDLE

```c
// 0xE62A9E552D9C4407
void _RELEASE_SCRIPT_HANDLE(Any p0);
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
 "estimate": "SCRIPT::_RELEASE_SCRIPT_HANDLE",
 "estimate_confidence": "low",
 "estimate_evidence": "Stub: empty handler taking one cell; scripts call it only when 0x217B (a stub returning 0) reports the object registered, during cleanup; name from the call pattern only"
}
```
