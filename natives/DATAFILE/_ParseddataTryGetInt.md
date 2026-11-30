---
ns: DATAFILE
aliases: ["PARSEDDATA_TRY_GET_VECTOR"]
confidence: rage.tools exe-ghidra-medium
---
## _PARSEDDATA_TRY_GET_INT

```c
// 0x1883A66F05E02502
BOOL _PARSEDDATA_TRY_GET_INT(int fileId, Hash key, Any* outValue, int nodeIndex);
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
 "rva": "0x03CD5300",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "Finds parsed-data node via PARSEDDATA find-child helpers, then FUN_1414f6b10 reads field: type 3 int, or type 2 float cast to int, into out; returns found. Scripts: if (x(file, Hash(\"val\"), &v, idx)) return v; else default.",
 "estimate": "DATAFILE::PARSEDDATA_TRY_GET_VECTOR",
 "estimate_confidence": "low"
}
```
