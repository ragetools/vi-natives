---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_ACTIVE_MAP_STATE

```c
// 0xD27A19DCD53DA5DB
unsigned int _GET_ACTIVE_MAP_STATE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C190F0",
 "calls": 100,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "key hash -> record of DAT_14ab7eb00 (the table 0xEB259A73699446F5 fills) -> current value hash +0x130, 0 if absent; scripts compare it with value hashes such as 0x5534050D \"destroyed\" (key 0x862CC2D5) and 0x105741FA; noun as for EB25"
}
```
