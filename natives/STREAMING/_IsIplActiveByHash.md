---
ns: STREAMING
aliases: ["_IS_GAMEPLAY_HASH_ENABLED"]
confidence: rage.tools exe-ghidra-consensus
---
## _IS_IPL_ACTIVE_BY_HASH

```c
// 0x81CFD7C096D67A69
BOOL _IS_IPL_ACTIVE_BY_HASH(Hash iplHash);
```

## Parameters
* **iplHash**:

## Return value

## Research
```json
{
 "rva": "0x03C0EC10",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(hash) -> membership in the hash set at DAT_14aae3b70+0x30/+0x38 (0x28-byte slots), then reads a state byte from the slot's record. One caller calls SET_ALL_MAPDATA_CULLED when it is false. Official name in window with the signature; subsystem not confirmed. | blind second reading: _IS_IPL_ACTIVE_BY_HASH"
}
```
