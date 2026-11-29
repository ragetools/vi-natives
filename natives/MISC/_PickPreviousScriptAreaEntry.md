---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _PICK_PREVIOUS_SCRIPT_AREA_ENTRY

```c
// 0x526663DE0590F705
int _PICK_PREVIOUS_SCRIPT_AREA_ENTRY(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8E8A0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(area id, hash) -> the entry before hash (wrapping) in the same extension 0x6A list (143e9a380); script uses it for the backward direction where 0x7924 is the forward one"
}
```
