---
ns: AUDIO
aliases: ["_AUDIO_ASSET_ITEM_IS_LOADED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _AUDIO_ASSET_ITEM_CURRENTLY_LOADED

```c
// 0x18FA57490F9BD54C
BOOL _AUDIO_ASSET_ITEM_CURRENTLY_LOADED(int item);
```

## Parameters
* **item**:

## Return value

## Research
```json
{
 "rva": "0x04BF1610",
 "calls": 13,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "FUN_145e90120: item pool slot vfunc +0x20 -> bool (same slot DD2C reads on assets); scripts return early unless true before activating or deactivating the item; IS_LOADED meaning, worded to sort before ITEM_DEACTIVATE_FROM_ENTITY | third blind reading agrees: _AUDIO_ASSET_ITEM_DATA_IS_LOADED"
}
```
