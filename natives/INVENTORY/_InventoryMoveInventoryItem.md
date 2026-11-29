---
ns: INVENTORY
confidence: rage.tools exe-behaviour-medium
---
## _INVENTORY_MOVE_INVENTORY_ITEM

```c
// 0x6B17F62D4AAF7658
int _INVENTORY_MOVE_INVENTORY_ITEM(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8AFA0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Builds a request of script type 0x9D558BEDBAF47087 (source guid +0x14, target guid +0x24, slot +0x34, quantity +0x38) with reason hash 0xDFADCFB3 = joaat(\"Moved\"), checks the reason is allowed (143ea4b70) and submits it (142ed6280), returning a transaction id or DAT_14ab3cd80; script runs the 0xDB7F validation first; RDR2 community name; sorts before _INVENTORY_RELEASE_ITEM_COLLECTION, the next ha"
}
```
