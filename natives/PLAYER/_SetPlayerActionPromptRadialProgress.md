---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_PROMPT_RADIAL_PROGRESS

```c
// 0x6835F9ADE2D4DF71
void _SET_PLAYER_ACTION_PROMPT_RADIAL_PROGRESS(int p0, BOOL p1, float p2, BOOL p3, float p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x04507A00",
 "calls": 11,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_PROMPT_RADIAL_PROGRESS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction, bool, int, bool, float) -> FUN_1445110b0: class 0xD5CBB7E8 object; only while FUN_1450735d0(+0x1e0 state) holds writes +0x93c bool, +0x940 int, +0x944 bool, +0x948 float, the fields right after the progress float +0x930 that 0x45D6 writes; scripts pass angle/360 and accumulated control values; sorts just after PROMPT_PROGRESS (a PROGRESS_ suffix would sort before it)"
}
```
