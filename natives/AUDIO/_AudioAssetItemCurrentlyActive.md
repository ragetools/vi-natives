---
ns: AUDIO
aliases: ["_AUDIO_ASSET_ITEM_IS_ACTIVE"]
confidence: rage.tools exe-ghidra-consensus
---
## _AUDIO_ASSET_ITEM_CURRENTLY_ACTIVE

```c
// 0x454D276746C6CF29
BOOL _AUDIO_ASSET_ITEM_CURRENTLY_ACTIVE(int item);
```

## Parameters
* **item**:

## Return value

## Research
```json
{
 "rva": "0x04BF15B0",
 "calls": 83,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "FUN_144c0f9f0: item pool slot vfunc +0x28 -> bool; scripts deactivate the item (DEACTIVATE_FROM_FRONTEND/_FROM_ENTITY) when true and activate it when 0x18FA is true and this false; IS_ACTIVE meaning, worded to sort between ITEM_CREATE and ITEM_DEACTIVATE | blind second reading: _AUDIO_ASSET_ITEM_IS_ACTIVE"
}
```
