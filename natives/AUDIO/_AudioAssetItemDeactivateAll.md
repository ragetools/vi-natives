---
ns: AUDIO
aliases: ["AUDIO_STREAM_PAUSE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _AUDIO_ASSET_ITEM_DEACTIVATE_ALL

```c
// 0xAC83B9026F5A7956
void _AUDIO_ASSET_ITEM_DEACTIVATE_ALL(int item);
```

## Parameters
* **item**:

## Research
```json
{
 "rva": "0x04BF1670",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "FUN_144c0f9a0: item pool slot, if its instance object (+0x28) exists call that object's vfunc +0x28; one native.cs wrapper taking only the item; placed by order between 0x18FA and ITEM_DEACTIVATE_FROM_ENTITY, action a guess | third blind reading agrees: _AUDIO_ASSET_ITEM_DEACTIVATE_ALL"
}
```
