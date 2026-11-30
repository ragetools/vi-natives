---
ns: DATAFILE
confidence: rage.tools exe-ghidra-consensus
---
## _PARSEDDATA_CLOSE_FILE

```c
// 0x2B63C47A5A5303F0
void _PARSEDDATA_CLOSE_FILE(int fileId);
```

## Parameters
* **fileId**:

## Research
```json
{
 "rva": "0x03CD4D80",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Finds the request in the DAT_14aad45a0 list by id (the lookup PARSEDDATA_IS_FILE_LOADED uses) and calls its release vfunc +0x20; gamemodes calls it when PARSEDDATA_IS_FILE_LOADED is still true after _PARSEDDATA_UNLOAD_FILE | blind second reading: _PARSEDDATA_CLOSE_FILE"
}
```
