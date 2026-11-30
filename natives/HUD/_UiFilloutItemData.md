---
ns: HUD
aliases: ["UI_FILLOUT_ITEM_DATA"]
confidence: rage.tools estimate low
---
## _UI_FILLOUT_ITEM_DATA

```c
// 0x8459F1A210ACB326
BOOL _UI_FILLOUT_ITEM_DATA(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044CB570",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "HUD::_UI_FILLOUT_ITEM_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks the id up in hash table DAT_149e24d70 (0x48-byte entries), returns false if absent, else writes id and fields into the out struct; script returns early when it fails; subsystem guessed"
}
```
