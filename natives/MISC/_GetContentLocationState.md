---
ns: MISC
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_CONTENT_LOCATION_STATE

```c
// 0xAD99F2BEBF0B1BA8
int _GET_CONTENT_LOCATION_STATE(int location);
```

## Parameters
* **location**:

## Return value

## Research
```json
{
 "rva": "0x03CD1190",
 "calls": 13,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "143ce3020 looks the location hash up in table 0x149e25070/78 (content locations) and returns byte +0x14, else 1 or 5 from child +0x34 and flag bits 10/7 of +0x10, else 0; gamemodes compares the result with 1 and passes it to a setter. | third blind reading agrees: _GET_CONTENT_LOCATION_STATE"
}
```
