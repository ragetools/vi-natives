---
ns: NETWORK
confidence: rage.tools estimate low
---
## _NETWORK_CHECK_PRIVILEGE_FOR_GAMER_HANDLE

```c
// 0x7CA254F9DFD62ED1
unsigned int _NETWORK_CHECK_PRIVILEGE_FOR_GAMER_HANDLE(Any* p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04C149B0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "NETWORK::_NETWORK_CHECK_PRIVILEGE_FOR_GAMER_HANDLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (gamer handle*, unused int) -> import handle 1417592b0, compare with the local gamer (1412b7e30/1407cc8f0), returns 2 when it is the local gamer else 0; callers treat 2 as allowed and otherwise start an async Task per handle; status semantics guessed"
}
```
