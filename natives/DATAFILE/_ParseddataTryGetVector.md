---
ns: DATAFILE
aliases: ["PARSEDDATA_TRY_GET_VECTOR4"]
confidence: rage.tools exe-ghidra-medium
---
## _PARSEDDATA_TRY_GET_VECTOR

```c
// 0x393274A71CE3067D
BOOL _PARSEDDATA_TRY_GET_VECTOR(int fileId, Hash key, Vector3* outValue, int nodeIndex);
```

## Parameters
* **fileId**:
* **key**:
* **outValue**:
* **nodeIndex**:

## Return value

## Research
```json
{
 "rva": "0x03CD5360",
 "calls": 3,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "Same parsed-data node lookup as the int sibling; FUN_1417c7980 writes three floats to out, out+4, out+8 (a Vector3); scripts return the 2-cell value when true, default otherwise.",
 "estimate": "DATAFILE::PARSEDDATA_TRY_GET_VECTOR4",
 "estimate_confidence": "low"
}
```
