---
ns: NETWORK
confidence: rage.tools estimate low
---
## _NETWORK_GET_PROFILE_DATA_FROM_HANDLE

```c
// 0x3F5312683BF8A426
void _NETWORK_GET_PROFILE_DATA_FROM_HANDLE(Any* p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C14C60",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "NETWORK::_NETWORK_GET_PROFILE_DATA_FROM_HANDLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (gamer handle*, 56-byte out struct) -> 141759120: imports handle (1417592b0), fills +0xc/+0x10 ids, +0x14..+0x20 values by keys 0xd983a829/0x1942dd0e/0x133d3539/0x8141e5e4, +0x28 string, +0x30 valid byte; callers pass NETWORK_GET_LOCAL_HANDLE and test f_30; which profile record is not identified"
}
```
