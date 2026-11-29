---
ns: DATAFILE
confidence: rage.tools exe-behaviour-medium
---
## _PARSEDDATA_DOES_FILE_EXIST

```c
// 0x9E8EDC53B061C128
BOOL _PARSEDDATA_DOES_FILE_EXIST(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD4DD0",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(file hash) -> bool: 14294eff0 probes the hashed registry DAT_14abcc548/550/538 and tests (~entry[1] & 0x3fffff) != 0; 0xBE0C checks it before loading and shared.cs only loads when it holds; sorts before _PARSEDDATA_FIND_CHILD"
}
```
