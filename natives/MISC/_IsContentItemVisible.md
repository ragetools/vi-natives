---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_CONTENT_ITEM_VISIBLE

```c
// 0x0D225FE03F489D7F
BOOL _IS_CONTENT_ITEM_VISIBLE(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD3F20",
 "calls": 30,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_IS_CONTENT_ITEM_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int hash, 2-cell value) -> FUN_142b33580 lookup in the sibling map DAT_1492dff80/88 with the 2-cell value converted by FUN_145335670, as 91F7 does; called near UNLOCK_IS_UNLOCKED; sorts after 0x42123B and before 0xABB2 / IS_DOOR_CLOSED; noun follows 0x42123B, meaning unread"
}
```
