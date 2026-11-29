---
ns: COLLECTABLE
confidence: rage.tools exe-behaviour-medium
---
## _COLLECTABLE_GET_DATA_HASH

```c
// 0x3812C7965DE32F7B
BOOL _COLLECTABLE_GET_DATA_HASH(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03CCF040",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(collectable, key, &out): data value vfunc +0x40 (4 bytes); wrappers feed the result to System.Enum.IsDefined of hash-backed enums and the category twin 0xD33450A27D183474 is compared with joaat(\"invalid\") 0x8451F94F"
}
```
