---
ns: TASK
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_ANIM_ITEM_TYPE

```c
// 0xC2A6ED8C4CBB1F64
int _GET_ANIM_ITEM_TYPE(int animItem);
```

## Parameters
* **animItem**:

## Return value

## Research
```json
{
 "rva": "0x04952D70",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(anim item id) -> 145e86940 looks the item up in the anim-item store (141a93990, shared with _SELECT_ANIM_ITEM/_MARK_ANIM_ITEM_USED) and returns its vfunc +0x30 value | third blind reading agrees: _GET_ANIM_ITEM_TYPE"
}
```
