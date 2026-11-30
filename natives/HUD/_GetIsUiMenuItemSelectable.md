---
ns: HUD
aliases: ["GET_IS_TUTORIAL_FLAG_SET"]
confidence: rage.tools estimate low
---
## _GET_IS_UI_MENU_ITEM_SELECTABLE

```c
// 0xD3F95347D3DD9734
BOOL _GET_IS_UI_MENU_ITEM_SELECTABLE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BED00",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "HUD::_GET_IS_UI_MENU_ITEM_SELECTABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f5f00(index): bounds-checks against a manager's count +0x16c and returns byte +0x11 of the 0x18-byte entry at +0x170; shared.cs tests it on a SELECT input with the item index before invoking the menu callback."
}
```
