---
ns: PLAYER
aliases: ["_SET_SHOW_INFO_CARD"]
confidence: rage.tools estimate low
---
## _SET_SPOT_LIGHT_BLOCKED_FOR_PLAYER

```c
// 0x4C0C8FDC23977D64
void _SET_SPOT_LIGHT_BLOCKED_FOR_PLAYER(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04508AF0",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_SPOT_LIGHT_BLOCKED_FOR_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, bool) -> FUN_14450fcb0: player-info component FUN_144da6540 +0xf75 = bool; clublaunchparty and shared set 1 then 0 around scripted conversations and _ANIMPOSTFX_STOP_STACKHASH_POSTFX; RDR2 SET_SHOW_INFO_CARD does not sort here; the name is only an order placeholder: it lies between 0x52D6 (light selection) and the light cone setters, so it is SET_SP.. after SET_SPECIAL_ABI"
}
```
