---
ns: PLAYER
aliases: ["_CLEAR_PLAYER_INTERACTIVE_FOCUS_TARGET"]
confidence: rage.tools exe-ghidra-medium
---
## _CLEAR_PLAYER_VIEW_FOCUS_ENTITY

```c
// 0x7AB3709D6F72B48D
void _CLEAR_PLAYER_VIEW_FOCUS_ENTITY(int player);
```

## Parameters
* **player**:

## Research
```json
{
 "rva": "0x044FD6D0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(player): focus component +0x10C0: entity ref +0x700 released, +0x720 = -1.0, f8100 reset, +0x734 = 0; scripts call it after 0xAE02 (_SET_PLAYER_VIEW_FOCUS_ENTITY est.) with no entity and after _DISABLE_PLAYER_INTERACTIVE_FOCUS_PRESET",
 "estimate": "PLAYER::_CLEAR_PLAYER_INTERACTIVE_FOCUS_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player) -> FUN_14451b790: player ped component +0x10C0 (the interactive focus component _CLEAR_PLAYER_INTERACTIVE_FOCUS clears) -> FUN_1440f8090(comp, 0, -1.0f); scripts call it right after _DISABLE_PLAYER_INTERACTIVE_FOCUS_PRESET and 0xAE02983B35A67F71(player, null, &out); what slot 0 holds is open"
}
```
