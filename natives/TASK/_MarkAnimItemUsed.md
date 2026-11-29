---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _MARK_ANIM_ITEM_USED

```c
// 0x2EBDAACF261592AA
int _MARK_ANIM_ITEM_USED(int p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04952DB0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "FUN_1415c49f0 on the item store: when the item exists and vtable+0x20 holds, stores expiry = now + cooldown * random(0.8..1.2), cooldown chosen by the item's byte +0x30 (vtable+0x270) from the table 7200/1500/300/0 s, together with the 16-byte owner Guid; clip and motion items are also tracked by dict hash (+0x14); always returns 1; script calls it with the same owner Guid right after a successful pick"
}
```
