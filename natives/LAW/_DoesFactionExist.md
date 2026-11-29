---
ns: LAW
confidence: rage.tools exe-behaviour-medium
---
## _DOES_FACTION_EXIST

```c
// 0x65A35CABEDA0A9B5
BOOL _DOES_FACTION_EXIST(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C07650",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(hash) -> bool: FUN_142085200 -> 140c5f790 looks the hash up in the open-addressed map DAT_14a9e8ae8 (count 14a9e8ae0), the map the law code 142af6770 also reads; scripts fall back to 0x11CA4541 \"law\" (a faction) when it is false and then call ped-faction checks"
}
```
