---
ns: GRAPHICS
confidence: rage.tools exe-behaviour-medium
---
## _ADD_DECAL_WITH_PARAMS

```c
// 0xD5FD8059A5ADD7F7
int _ADD_DECAL_WITH_PARAMS(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C044E0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(decal struct) -> int: 143c390b0 packs RGBA floats*255 and calls 140b6e2c0, the decal adder ADD_DECAL (0xDB10) reaches through 143c38e20, plus an attach entity (+4) and flags +0x75..+0x7a; sorts before ADD_DECAL (suffix before base) and after _ADD_CHILD_GOAL_CONTEXT"
}
```
