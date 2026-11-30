---
ns: HUD
aliases: ["_SET_MISSION_HUD_STATE"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_MISSION_HUD_ITEM_STATE

```c
// 0xAB3E6B51C60B5BE5
void _SET_MISSION_HUD_ITEM_STATE(int state);
```

## Parameters
* **state**:

## Research
```json
{
 "rva": "0x044CD730",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(int) -> 1444cf440 -> 142396210 mission HUD model int +0x15c (binding +0x8); scripts pass 1 when building the HUD item and 0 on stage 8/teardown. Meaning guessed. | blind second reading: _SET_MISSION_HUD_ITEM_RANK"
}
```
