---
ns: DATAFILE
aliases: ["PARSEDDATA_TRY_GET_FLOAT"]
confidence: rage.tools exe-ghidra-medium
---
## _PARSEDDATA_TRY_GET_BOOL

```c
// 0x8FC37BBA67E67836
BOOL _PARSEDDATA_TRY_GET_BOOL(int fileId, Hash key, BOOL* outValue, int node);
```

## Parameters
* **fileId**:
* **key**:
* **outValue**:
* **node**:

## Return value

## Research
```json
{
 "rva": "0x03CD5120",
 "calls": 3,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "Same file/node lookup, then 14194de50 writes a byte: int entry (type 3) != 0 or bool entry (type 4); script wrapper Method_9 returns out or the default; one of the 4/1 typed getters after PARSEDDATA_IS_FILE_LOADED",
 "estimate": "DATAFILE::PARSEDDATA_TRY_GET_FLOAT",
 "estimate_confidence": "low"
}
```
