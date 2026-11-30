---
ns: HUD
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_MISSION_HUD_LIST_VISIBLE

```c
// 0x17C0A88F751A05B8
void _SET_MISSION_HUD_LIST_VISIBLE(BOOL toggle);
```

## Parameters
* **toggle**:

## Research
```json
{
 "rva": "0x044CDB00",
 "calls": 66,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "gated mission-HUD model setter on DAT_149e24de0 (only when +0x1bc==1 and +0x1b8==0), writes byte +0x1a2; 66 sites set it 1 when the HUD list f_C8 count is 0 just before appending its first entry, 0 when the list is cleared | third blind reading agrees: _SET_MISSION_HUD_LIST_VISIBLE"
}
```
