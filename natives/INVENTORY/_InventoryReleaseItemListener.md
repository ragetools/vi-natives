---
ns: INVENTORY
aliases: ["INVENTORY_REFRESH_INVENTORY"]
confidence: rage.tools exe-ghidra-consensus
---
## _INVENTORY_RELEASE_ITEM_LISTENER

```c
// 0xBDAD82FDFA0F51C5
void _INVENTORY_RELEASE_ITEM_LISTENER(int listenerId);
```

## Parameters
* **listenerId**:

## Research
```json
{
 "rva": "0x03E8B0C0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(index < 20) -> vfunc +8 on slot 0x1498f7920 + i*0x50; shared.cs calls it once the delegate list of a subscription is empty, then drops the entry; sibling of 0x54BB with a 20-slot table | blind second reading: _INVENTORY_RELEASE_TRANSFER_LISTENER"
}
```
