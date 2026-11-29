---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_ENTRIES_OF_LIST_IN_SCOPE

```c
// 0x7A7272897F7E8A4B
Entity _TAG_GET_ENTRIES_OF_LIST_IN_SCOPE(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04466740",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "(list, scope) -> 16-byte span {ptr, count, 4}: 144476870 -> 142a1cc10 list record, returns its +0x10 array and +0xc count; scripts loop it into _TAG_GET_PED; span form of shipped _TAG_GET_HASHES_OF_LIST_IN_SCOPE as _TAG_GET_LIST_ENTRIES is of _TAG_GET_LIST_HASHES"
}
```
