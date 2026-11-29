---
ns: SCRIPT
aliases: ["VI_GET_SCRIPT_INDEX_BY_NAME"]
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_VOLUME

```c
// 0x56681708268EE031
int _TAG_GET_VOLUME(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04467C40",
 "calls": 15907,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "FUN_1419b3170 -> FUN_1419b3310: name map at mgr+0x13050 -> index -> FUN_141fbcec0 int handle; results go to GET_VOLUME_COORDS, _CLEAR_VOLUME_AREA, IS_POINT_IN_VOLUME (15.9k calls)",
 "scripthook_vi_guess": "VI_GET_SCRIPT_INDEX_BY_NAME",
 "scripthook_vi_confidence": "verified-descriptive"
}
```
