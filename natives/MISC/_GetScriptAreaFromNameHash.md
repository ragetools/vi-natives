---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_SCRIPT_AREA_FROM_NAME_HASH

```c
// 0x07DF407B3A0722FF
int _GET_SCRIPT_AREA_FROM_NAME_HASH(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C19880",
 "calls": 1959,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "hash -> 14019bad0 (map DAT_14ab5d240 keyed by the raw hash, next to the id map DAT_14ab5d230) -> area +0x14 (its id), 0 if absent; the result feeds _APPLY_PRESET_TO_SCRIPT_AREA; 1959 calls"
}
```
