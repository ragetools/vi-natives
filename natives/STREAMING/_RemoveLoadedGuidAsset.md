---
ns: STREAMING
aliases: ["_REMOVE_ASSET"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _REMOVE_LOADED_GUID_ASSET

```c
// 0xE42A08FE3A4C3E6A
void _REMOVE_LOADED_GUID_ASSET(Any* assetGuid);
```

## Parameters
* **assetGuid**:

## Research
```json
{
 "rva": "0x04460DC0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Same request key as 0x739C (145335670 + mix), released through 142b38190; shared.cs releases what it requested with 0x739C | third blind reading agrees: _REMOVE_GUID_ASSET"
}
```
