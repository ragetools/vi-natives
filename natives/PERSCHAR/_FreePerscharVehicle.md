---
ns: PERSCHAR
aliases: ["_FREE_PERSCHAR_PED"]
confidence: rage.tools exe-ghidra-consensus
---
## _FREE_PERSCHAR_VEHICLE

```c
// 0xFC813BA1F986431C
void _FREE_PERSCHAR_VEHICLE(Hash perscharHash);
```

## Parameters
* **perscharHash**:

## Research
```json
{
 "rva": "0x04BCA380",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "perschar by hash -> +0x40 record's entity +0xb0; clears it from the ped (_SET_PERSCHAR_VEHICLE path, RESET_PED_LAST_VEHICLE shared), releases the handle; script calls with 'raul' after _WARP_PED_OUT_OF_VEHICLE | blind second reading: _FREE_PERSCHAR_FROM_VEHICLE"
}
```
