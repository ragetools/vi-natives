---
ns: DATAFILE
confidence: rage.tools estimate low
---
## _PARSEDDATA_CLOSE_FILE

```c
// 0x2B63C47A5A5303F0
void _PARSEDDATA_CLOSE_FILE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD4D80",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "DATAFILE::_PARSEDDATA_CLOSE_FILE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (file id) -> void: finds the request in the DAT_14aad45a0 list by id (14221e990, the lookup PARSEDDATA_IS_FILE_LOADED uses) and releases it (14221e960 -> 14221e930); same effect as _PARSEDDATA_UNLOAD_FILE; gamemodes calls it only when IS_FILE_LOADED then zeroes the id; sorts before 0x9E8E"
}
```
