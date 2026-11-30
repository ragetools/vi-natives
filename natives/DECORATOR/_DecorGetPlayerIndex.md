---
ns: DECORATOR
aliases: ["_DECOR_GET_INT64"]
confidence: rage.tools exe-ghidra-medium
---
## _DECOR_GET_PLAYER_INDEX

```c
// 0x6B9D823F6721FBB8
Any _DECOR_GET_PLAYER_INDEX(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CDA490",
 "calls": 275,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "same path as DECOR_GET_INT (entity decor extension, lookup by name) but checks decor type 7 and returns the qword at +0x18; type 7 is written by DECOR_SET_PLAYER_INDEX (0xC7E1); INT64 has DECOR_GET_INT as a prefix and so sorts before it, against the layout"
}
```
