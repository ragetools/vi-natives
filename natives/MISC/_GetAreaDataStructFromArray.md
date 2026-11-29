---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_AREA_DATA_STRUCT_FROM_ARRAY

```c
// 0xE519187503FADA24
BOOL _GET_AREA_DATA_STRUCT_FROM_ARRAY(int p0, int p1, int p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03C19390",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(area id, key, index, &struct) -> 143c1f0d0: same keyed area data (14186bbc0), entry of type 6 (array), element index of type 0xc or 0xd copied into the struct by its type hash (0x66d0d6ad, 0x69717209); sorts after _GET_AREA_DATA_INT and before 74D8"
}
```
