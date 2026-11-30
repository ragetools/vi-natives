---
ns: PLAYER
aliases: ["VI_FILL_PLAYER_SPECIAL_ABILITY_PART", "_RESET_PLAYER_SPECIAL_FOCUS_SLOT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _RESET_PLAYER_SPECIAL_ABILITY_PART

```c
// 0xFBAEC2554BC03245
void _RESET_PLAYER_SPECIAL_ABILITY_PART(Ped p0, int slot, int part);
```

## Parameters
* **p0**:
* **slot**:
* **part**:

## Research
```json
{
 "rva": "0x04505C50",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(ped, slot, part 0..2): special ability slot object +0x70+slot*8 gets 1.0 at +0x50/+0x54/+0x58; shared.cs calls (ped,0,1) as the alternative to _MODIFY_INFINITE_TRAIL_VISION(ped,0,0); modpapi: FILL_PLAYER_SPECIAL_ABILITY_PART | third blind reading agrees: _RESET_PLAYER_SPECIAL_ABILITY_MULTIPLIER",
 "scripthook_vi_guess": "VI_FILL_PLAYER_SPECIAL_ABILITY_PART",
 "scripthook_vi_confidence": "inferred-medium"
}
```
