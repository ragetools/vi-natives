---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_PERSCHAR_INDEX

```c
// 0x29BD103B42C45009
Entity _TAG_GET_PERSCHAR_INDEX(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04467490",
 "calls": 547,
 "arg_cells": 1,
 "return_cells": 2,
 "evidence": "1444733c0 -> 142a09ee0 -> 142a09e60: PERSCHAR table +0x13090 slot (0x40 stride) +0x18, 16 bytes; scripts pass it to _GET_PERSCHAR_PED_INDEX (158) and _FORCE_DESPAWN_PERSCHAR (70); sister of 0x3A50DE2EA1CAA9DD which reads +0x28"
}
```
