---
ns: TASK
confidence: rage.tools estimate low
---
## _IS_ANIM_ITEM_DEBUG_OVERRIDE_ACTIVE

```c
// 0x883D8E175F579543
int _IS_ANIM_ITEM_DEBUG_OVERRIDE_ACTIVE();
```

## Return value

## Research
```json
{
 "rva": "0x04952B60",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "TASK::_IS_ANIM_ITEM_DEBUG_OVERRIDE_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "stub: handler writes constant 0 to the return slot; sits among the anim-item natives (_SELECT_ANIM_ITEM, _GET_ANIM_ITEM_CLIP_DATA); siblings 0x883D8E16/18 return 0 and 1"
}
```
