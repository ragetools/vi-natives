---
ns: STREAMING
confidence: rage.tools estimate low
---
## _REQUEST_TYPED_ASSETS_ASYNC

```c
// 0xBD5AB7AE2F0DABE6
Any _REQUEST_TYPED_ASSETS_ASYNC(Any* p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044C24E0",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "STREAMING::_REQUEST_TYPED_ASSETS_ASYNC",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (array of 64-bit asset keys, cancellation token, int) -> Task: FUN_1444f14c0 checks every key with FUN_144f66960 (the lookup 0xD1ACB47F, estimated _DOES_TYPED_ASSET_EXIST, uses; scripts filter the keys through it first), builds a request (FUN_1429e8e30, vtable 0x1463098d0) and submits it to manager FUN_140a54d90 vfunc +0x98; scripts await Task.get_IsCompleted; noun follows 0xD1AC's"
}
```
