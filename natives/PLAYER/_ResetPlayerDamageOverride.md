---
ns: PLAYER
confidence: rage.tools estimate low
---
## _RESET_PLAYER_DAMAGE_OVERRIDE

```c
// 0xB7B70316C9EB9659
void _RESET_PLAYER_DAMAGE_OVERRIDE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04505BB0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_RESET_PLAYER_DAMAGE_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player) -> void: FUN_140b44e50 clears bit 1 of byte +0x17 of the player ped's component 0x15 (FUN_145049640) and re-applies FUN_14151a710(comp +0x20, byte +0x2d of FUN_140b44ec0's object); SET_PLAYER_HEALTH_RECHARGE_MULTIPLIER writes another field (player info +0x7c), so the earlier estimate RESET_PLAYER_HEALTH_RECHARGE_MULTIPLIER is not supported; sorts before RESET_PLAYER_INPUT_"
}
```
