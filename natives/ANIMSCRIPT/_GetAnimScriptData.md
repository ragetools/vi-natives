---
ns: ANIMSCRIPT
confidence: rage.tools exe-behaviour
---
## _GET_ANIM_SCRIPT_DATA

```c
// 0xC4B8BF0E06733F78
Any _GET_ANIM_SCRIPT_DATA(unsigned int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x02BB2D30",
 "calls": 83,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Reads only cell 0 (u32 hash) and returns the pointer stored for it in the hash map 0x147bdd6a8/6b0, filled by 0x140fcf6b0 from the entries of the resource 0xB713FCE6 loaded through the store named \"AnimScriptDataStore\"; the function that then loads program 0xB407AF85 calls that loader. 83 sites: X(0x9A9D7DE0, 0) as SomeDataType; cell 1 always 0 and ignored"
}
```
