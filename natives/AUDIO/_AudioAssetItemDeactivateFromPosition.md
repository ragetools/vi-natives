---
ns: AUDIO
confidence: rage.tools exe-ghidra-medium
---
## _AUDIO_ASSET_ITEM_DEACTIVATE_FROM_POSITION

```c
// 0x5BCDDC748EB011D2
void _AUDIO_ASSET_ITEM_DEACTIVATE_FROM_POSITION(int item, Vector3 coords);
```

## Parameters
* **item**:
* **coords**:

## Research
```json
{
 "rva": "0x04BF1790",
 "calls": 92,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(item, vector): FUN_145b34c50 appends the position to the item's list (+0x50 cap, +0x54 count, +0x58 array) and writes 0x101 at +0x36 (deactivate flag); mirror of ITEM_ACTIVATE_FROM_POSITION; sorts between DEACTIVATE_FROM_FRONTEND and SET_VARIABLE_FLOAT",
 "estimate": "AUDIO::_AUDIO_ASSET_ITEM_DEACTIVATE_FROM_POSITION",
 "estimate_confidence": "high",
 "estimate_evidence": "order: (item, vector): FUN_145b34c50 appends the position to the item's list (+0x50 capacity, +0x54 count, +0x58 array) and writes word 0x101 at +0x36 (deactivate flag); scripts call it before _AUDIO_ASSET_ITEM_DEACTIVATE_FROM_FRONTEND on items they activated at a position; sorts right after DEACTIVATE_FROM_FRONTEND"
}
```
