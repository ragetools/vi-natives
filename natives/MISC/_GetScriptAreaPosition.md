---
ns: MISC
aliases: ["VI_GET_AREA_COORDS"]
confidence: rage.tools exe-behaviour-medium
---
## _GET_SCRIPT_AREA_POSITION

```c
// 0xF77F6F37AB9B41BA
Vector3 _GET_SCRIPT_AREA_POSITION(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C19A50",
 "calls": 940,
 "arg_cells": 1,
 "return_cells": 2,
 "evidence": "area id (144f1f810) -> shape (+0x18) vfunc +0x20 -> Vector3, zero if absent; scripthook-vi: VI_GET_AREA_COORDS; COORDS would sort before NAME_HASH, so POSITION",
 "scripthook_vi_guess": "VI_GET_AREA_COORDS",
 "scripthook_vi_confidence": "verified-descriptive"
}
```
