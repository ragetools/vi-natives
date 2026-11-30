---
ns: STREAMING
aliases: ["_LOAD_ASSET"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _LOAD_GUID_ASSET

```c
// 0x739CE144D3B98AE5
Any _LOAD_GUID_ASSET(Any* assetGuid);
```

## Parameters
* **assetGuid**:

## Return value

## Research
```json
{
 "rva": "0x04460710",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Same as 0x87B3 without the extra key: Guid ref -> id -> request key, inserted in request table 147bd7930 (0x910-byte slots), key returned; released later by 0xE42A | third blind reading agrees: _LOAD_GUID_ASSET"
}
```
