---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _PICK_NEXT_SCRIPT_AREA_ENTRY

```c
// 0x7924F9AB59D03AFB
int _PICK_NEXT_SCRIPT_AREA_ENTRY(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8E830",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(area id, hash) -> the entry after hash (wrapping) in the area's extension 0x6A list of (hash, weight) pairs, or a weighted random one when absent (143e9a420); script cycles it from 0x729B to list every entry and to step forward"
}
```
