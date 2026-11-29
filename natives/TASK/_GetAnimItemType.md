---
ns: TASK
confidence: rage.tools estimate low
---
## _GET_ANIM_ITEM_TYPE

```c
// 0xC2A6ED8C4CBB1F64
int _GET_ANIM_ITEM_TYPE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04952D70",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "TASK::_GET_ANIM_ITEM_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (anim item id) -> int: 145e86940 finds the item in the table of 141a93990 (+8 -> +0x10/+0x18) and returns its vfunc +0x30 value; B407AF85 calls it right after _MARK_ANIM_ITEM_USED with the same id and tests != 0; what the int is is guessed"
}
```
