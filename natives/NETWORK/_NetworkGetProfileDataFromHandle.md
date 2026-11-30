---
ns: NETWORK
confidence: rage.tools exe-ghidra-consensus-3
---
## _NETWORK_GET_PROFILE_DATA_FROM_HANDLE

```c
// 0x3F5312683BF8A426
void _NETWORK_GET_PROFILE_DATA_FROM_HANDLE(Any* gamerHandle, Any* outData);
```

## Parameters
* **gamerHandle**:
* **outData**:

## Research
```json
{
 "rva": "0x04C14C60",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(gamer handle*, 56-byte out) -> 141759120: imports handle, fills +0xc/+0x10 ids, +0x14..+0x20 values keyed 0xd983a829/0x1942dd0e/0x133d3539/0x8141e5e4, +0x28 a string, +0x30 a flag; scripts pass NETWORK_GET_LOCAL_HANDLE. | third blind reading agrees: _NETWORK_GET_PROFILE_INFO_FROM_HANDLE"
}
```
