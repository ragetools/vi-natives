---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _GET_DOOR_TARGET_OPEN_RATIO

```c
// 0xA35FFAE3A19190C1
float _GET_DOOR_TARGET_OPEN_RATIO(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD1C10",
 "calls": 66,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(door id 64-bit) -> float: FUN_143ce2930 = door record (FUN_140686700) half-float +0xEE converted with vcvtph2ps (the maps' target ratio +0xEE; the current ratio +0xEA is _GET_DOOR_OPEN_RATIO, the handler just before); used with IS_DOOR_CLOSED"
}
```
