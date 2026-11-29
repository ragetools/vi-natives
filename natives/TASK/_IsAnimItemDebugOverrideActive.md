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
 "estimate_evidence": "confidence:low: () -> 0: a stub returning the constant 0 (sibling ids 0x883D8E16/0x883D8E18 return 0 and 1); B407AF85 ORs it with state==5/8 after _GET_ANIM_ITEM_CLIP_DATA, so it forces a path in a debug build; block 0x4952b20..0x4953210 is not name-sorted"
}
```
