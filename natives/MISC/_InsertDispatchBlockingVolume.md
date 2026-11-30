---
ns: MISC
aliases: ["_ADD_DISPATCH_SPAWN_BLOCKING_AREA"]
confidence: rage.tools exe-ghidra-medium
---
## _INSERT_DISPATCH_BLOCKING_VOLUME

```c
// 0xF7BDEBD95D2A5D9D
int _INSERT_DISPATCH_BLOCKING_VOLUME(Volume p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E82750",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "volume form of 0x55DF: same 16-slot pool at 0x1498f8290 (freed by REMOVE_DISPATCH_SPAWN_BLOCKING_AREA), fills the free slot from a resolved volume and returns index or -1; ADD_ sorts before GET_LINE_PLANE_INTERSECTION, so the dump name breaks the order"
}
```
