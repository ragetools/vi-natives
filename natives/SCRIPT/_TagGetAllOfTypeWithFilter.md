---
ns: SCRIPT
aliases: ["_TAG_GET_ACTIVE_OF_TYPE_WITH_FILTER"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TAG_GET_ALL_OF_TYPE_WITH_FILTER

```c
// 0xDC541B712B2C9D03
Any _TAG_GET_ALL_OF_TYPE_WITH_FILTER(unsigned int p0, Any p1, Any p2, Any p3, Any p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x04466360",
 "calls": 64,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "Called (Hash('ped'|'vehicle'), zeroed 4-cell filter); result is an array iterated with foreach over 3-cell items. Shares list-hash helpers with GET_LIST_HASHES; handler passes only the first cell. | third blind reading agrees: _TAG_GET_ALL_OF_TYPE_WITH_FILTER"
}
```
