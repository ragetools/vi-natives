---
ns: MISC
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_PROPERTY_INFO

```c
// 0x34F86AE695B4F660
void _GET_PROPERTY_INFO(Hash propertyHash, Any* outInfo);
```

## Parameters
* **propertyHash**:
* **outInfo**:

## Research
```json
{
 "rva": "0x0445E990",
 "calls": 93,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(hash,&struct): looks the hash up in the estate definition table (1414d9d20), copies +0x30/+0x34/+0x38 and builds two typed arrays into the struct; 93 calls, always beside 0x0BBFCA70F8D303A0 in realestate/gamemodes | third blind reading agrees: _GET_PROPERTY_INFO"
}
```
