---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _DETACH_SCRIPT_AREA_FROM_ENTITY

```c
// 0x2C7BE5A3FA68CDEF
BOOL _DETACH_SCRIPT_AREA_FROM_ENTITY(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C18C10",
 "calls": 83,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "143c20cb0: area 1413975d0(id), 142b09260 frees the 0x80-byte attachment object at area+0x38 (the one _ATTACH_SCRIPT_AREA_TO_ENTITY's 1418b3210 allocates there) and refreshes the area (140f139d0); bool arg additionally calls 1413975b0; returns area exists; scripts pass 0x2C024B66 area ids; sorts after _CREATE_SCRIPT_AREA"
}
```
