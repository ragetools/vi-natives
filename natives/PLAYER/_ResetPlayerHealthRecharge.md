---
ns: PLAYER
aliases: ["_RESET_PLAYER_DAMAGE_OVERRIDE"]
confidence: rage.tools exe-ghidra-medium
---
## _RESET_PLAYER_HEALTH_RECHARGE

```c
// 0xB7B70316C9EB9659
void _RESET_PLAYER_HEALTH_RECHARGE(int player);
```

## Parameters
* **player**:

## Research
```json
{
 "rva": "0x04505BB0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(player): clears bit 1 of +0x17 of the player ped's component and re-applies the recharge state via functions shared with _DISABLE_PED_HEALTH_RECHARGE; moneypartyhard calls it right after SET_PLAYER_HEALTH_RECHARGE_MULTIPLIER(player, 1.0)",
 "estimate": "PLAYER::_RESET_PLAYER_DAMAGE_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player) -> void: FUN_140b44e50 clears bit 1 of byte +0x17 of the player ped's component 0x15 (FUN_145049640) and re-applies FUN_14151a710(comp +0x20, byte +0x2d of FUN_140b44ec0's object); SET_PLAYER_HEALTH_RECHARGE_MULTIPLIER writes another field (player info +0x7c), so the earlier estimate RESET_PLAYER_HEALTH_RECHARGE_MULTIPLIER is not supported; sorts before RESET_PLAYER_INPUT_"
}
```
