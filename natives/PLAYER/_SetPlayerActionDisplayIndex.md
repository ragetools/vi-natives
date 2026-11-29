---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_DISPLAY_INDEX

```c
// 0xE7AB508CEB716DB9
void _SET_PLAYER_ACTION_DISPLAY_INDEX(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04507150",
 "calls": 19,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_DISPLAY_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction, int) -> FUN_14581d190: class 0xD5CBB7E8 object (FUN_1409e4c30) +0x270 = int, +0x274 = 0; callers guard idx >= 0 after _ADD_INTERACTION_OPTION_FLAG calls; sits after SET_PED_SHOULD_IGNORE_AVOIDANCE_VOLUMES (0x4507010, a ped/int<3 handler that fits its name) and before the group setter _SET_PLAYER_ACTION_POINT_APPEARANCE (0x4507350), so a SET_INTERACTION_* name breaks o"
}
```
