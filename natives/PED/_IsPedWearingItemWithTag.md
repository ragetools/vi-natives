---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _IS_PED_WEARING_ITEM_WITH_TAG

```c
// 0x71047516D733B7C2
BOOL _IS_PED_WEARING_ITEM_WITH_TAG(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8C1C0",
 "calls": 145,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(ped, key, value) -> bool: FUN_1427aa550 -> FUN_1427a8b60(appearance + 200, key, layers 7, value) walks the worn items' definitions, binary searches a sorted (key, count, values) table and returns true if value is listed under key; key and value as tag category and tag is a guess; sorts after IS_META_PED_USING_COMPONENT and before IS_POSITION_OCCUPIED"
}
```
