---
ns: PLAYER
aliases: ["VI_RESET_PLAYER_SPECIAL_ABILITY", "_RESTORE_PED_METER"]
confidence: rage.tools exe-ghidra-medium
---
## _RESET_PLAYER_SPECIAL_ABILITY

```c
// 0x5C6F8422C801AE63
void _RESET_PLAYER_SPECIAL_ABILITY(Ped p0, int slot);
```

## Parameters
* **p0**:
* **slot**:

## Research
```json
{
 "rva": "0x04505CD0",
 "calls": 15,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, slot): special ability slot +0x70+slot*8 reset (FUN_14282fe70, +0x50 block) and meter set to 1.0; called after _SPECIAL_ABILITY_SET_DISABLED and _MODIFY_INFINITE_TRAIL_VISION(ped,0,0); modpapi: RESET_PLAYER_SPECIAL_ABILITY",
 "estimate": "PLAYER::_RESTORE_PED_METER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, index): FUN_144512e50 takes the ped's 0x60000-class component slot 0x41 (FUN_141248370), entry +0x70+8*index, and FUN_14282fe70 resets it and sets 1.0 (FUN_143026300); scripts call (player, 0) when health drops below 20% and right before reading 0xCB465154(player,0) < 0.25; meter noun guessed; between RESET_PLAYER_INPUT_GAIT and the SET_ run",
 "scripthook_vi_guess": "VI_RESET_PLAYER_SPECIAL_ABILITY",
 "scripthook_vi_confidence": "inferred-medium"
}
```
