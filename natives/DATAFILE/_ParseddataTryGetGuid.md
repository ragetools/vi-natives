---
ns: DATAFILE
confidence: rage.tools exe-ghidra-medium
---
## _PARSEDDATA_TRY_GET_GUID

```c
// 0x8D855A807AA0B5BB
BOOL _PARSEDDATA_TRY_GET_GUID(int fileId, Hash key, Any* outGuid, int node);
```

## Parameters
* **fileId**:
* **key**:
* **outGuid**:
* **node**:

## Return value

## Research
```json
{
 "rva": "0x03CD51E0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "Same lookup, then 141898b60 takes the entry's string and parses it into 16 bytes written to out[0..1]; shared.cs reads the out as a System.Guid",
 "estimate": "DATAFILE::_PARSEDDATA_TRY_GET_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (file, key, &out, node) -> bool: fourth of the eight 4/1 typed getters 0xEE78..0x3932; shared.cs reads its out as a System.Guid (op_Inequality, 16 bytes zeroed on failure); the prefix is unsure: the run sits after _PARSEDDATA_UNLOAD_FILE (listing-guess), which TRY_ only passes if that name is wrong"
}
```
