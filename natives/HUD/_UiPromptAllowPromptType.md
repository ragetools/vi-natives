---
ns: HUD
aliases: ["_UPDATE_PLAYER_BLIP_LAYER_ENABLED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _UI_PROMPT_ALLOW_PROMPT_TYPE

```c
// 0x81B7D300CAD6E34D
void _UI_PROMPT_ALLOW_PROMPT_TYPE(int type, BOOL allow);
```

## Parameters
* **type**:
* **allow**:

## Research
```json
{
 "rva": "0x0450ACD0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(type 0/1, bool) on a player-side object reached by _UI_PROMPT_DELETE's helpers: type 1 sets bit 2 = !allow, type 0 bit 1 = !allow at +0x10; dronerace passes (0,0) at start and (0,1) at cleanup | third blind reading agrees: _UI_PROMPT_ALLOW_PROMPTS_OF_TYPE"
}
```
