---
ns: PED
aliases: ["_IS_NAMED_ASSET_VALID"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_META_PED_VARIATION_REQUEST_VALID

```c
// 0x9C41AE345C272F36
BOOL _IS_META_PED_VARIATION_REQUEST_VALID(Any p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8BFD0",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "12-byte request handle normalised (140b47170) and found in map 0x147895a28 under lock 0x147895a98 with entry +0x38 set; same map as _HAS_OUTFIT_REQUEST_LOADED/_RELEASE_OUTFIT_REQUEST, which scripts call when it is true | third blind reading agrees: _IS_META_PED_VARIATION_REQUEST_VALID"
}
```
