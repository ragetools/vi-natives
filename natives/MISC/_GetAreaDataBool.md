---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _GET_AREA_DATA_BOOL

```c
// 0x08A5D54B45F63C56
BOOL _GET_AREA_DATA_BOOL(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C19210",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(area id, key, &BOOL) -> 143c202e0: extension 0x9b of the area (14186bbc0), binary search for key, value type check vfunc+8(obj, 0), writes byte obj[1], returns found; _GET_AREA_DATA_INT (3c19330) is the same lookup with type 2, E519 types 6/0xc, 74D8 type 4; BOOL < .. < INT matches the address order"
}
```
