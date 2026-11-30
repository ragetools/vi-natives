---
ns: PLAYER
aliases: ["_RESET_PED_TRACKED_BY_PLAYER"]
confidence: rage.tools exe-ghidra-medium
---
## _RESET_PED_UI_PROMPTS_FOR_PLAYER

```c
// 0xA99AE56F6F8C13AB
void _RESET_PED_UI_PROMPTS_FOR_PLAYER(int player, Ped p1);
```

## Parameters
* **player**:
* **p1**:

## Research
```json
{
 "rva": "0x04505A10",
 "calls": 19,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(player, ped): player-info +0x1098 per-ped map, removes the ped's entry and frees it with FUN_142239f20 (shared with _MODIFY_PLAYER_UI_PROMPT); scripts call it with GET_PLAYER_INDEX beside _MODIFY_PLAYER_UI_PROMPT_FOR_PED",
 "estimate": "PLAYER::_RESET_PED_TRACKED_BY_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, ped): FUN_144513000 resolves the ped (CPed 0x94821659) and the player-info component (FUN_144da6540) +0x1098 map, FUN_14223bb30 removes the ped's entry (keyed by its pool handle) from it; scripts call it after TASK_HANDS_UP / _DISABLE_PED_AMBIENT_REACTIONS(ped,0) when releasing a ped; what the map tracks is unknown; RESET_PE < RESET_PLAYER_INPUT_GAIT"
}
```
