---
ns: PLAYER
aliases: ["VI_FILL_PLAYER_SPECIAL_ABILITY_PART"]
confidence: rage.tools estimate low
---
## _RESET_PLAYER_SPECIAL_FOCUS_SLOT

```c
// 0xFBAEC2554BC03245
void _RESET_PLAYER_SPECIAL_FOCUS_SLOT(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04505C50",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PLAYER::_RESET_PLAYER_SPECIAL_FOCUS_SLOT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped CPed, slot, int) -> void: FUN_144512e80 calls FUN_14282fea0(value) on slot object FUN_141248370(ped) +0x70 + slot*8, the slots 0xD7A5 writes; the script calls (ped, 0, 1) when a level is non-zero and _MODIFY_INFINITE_TRAIL_VISION(ped, 0, 0) otherwise; verb guessed, after RESET_PLAYER_INPUT_GAIT",
 "scripthook_vi_guess": "VI_FILL_PLAYER_SPECIAL_ABILITY_PART",
 "scripthook_vi_confidence": "inferred-medium"
}
```
