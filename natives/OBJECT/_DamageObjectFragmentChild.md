---
ns: OBJECT
aliases: ["_DAMAGE_OBJECT_FRAGMENT_BY_INDEX"]
confidence: rage.tools exe-ghidra-medium
---
## _DAMAGE_OBJECT_FRAGMENT_CHILD

```c
// 0x406466F555530CC3
void _DAMAGE_OBJECT_FRAGMENT_CHILD(Object p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C12D80",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Object frag inst: index bounded by the fragment type's child count, breaks that child off (glass check, then the frag break routine); official GTA V name, unused, in window CREATE_PICKUP < x < DELETE_OBJECT, cells match"
}
```
