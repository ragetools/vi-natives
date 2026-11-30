---
ns: DATAFILE
aliases: ["PARSEDDATA_TRY_GET_HASH"]
confidence: rage.tools exe-ghidra-medium
---
## _PARSEDDATA_TRY_GET_FLOAT

```c
// 0x8FB1D17D678986D9
BOOL _PARSEDDATA_TRY_GET_FLOAT(int fileId, Hash key, float* outValue, int node);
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
 "rva": "0x03CD5180",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "Same lookup, then 1418062e0 writes a float: float entry (type 2) or int entry (type 3) converted; scripts read Hash(\"val\") into it with a 0 default",
 "estimate": "DATAFILE::PARSEDDATA_TRY_GET_HASH",
 "estimate_confidence": "low"
}
```
