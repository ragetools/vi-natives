---
ns: PLAYER
confidence: rage.tools estimate low
---
## _REENABLE_PLAYER_ACTIONS

```c
// 0xB448D91A495F1B5F
void _REENABLE_PLAYER_ACTIONS();
```

## Research
```json
{
 "rva": "0x04504900",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PLAYER::_REENABLE_PLAYER_ACTIONS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> void: FUN_144514840 zeroes DAT_149e24f51, the mask 0xC42B2DC782D405C1 ORs bits into (handler 0x44fe380, DISABLE_PED_A..DISABLE_PLAYER_FIRING); FUN_140ae3570 refuses interactive focus while bit 3 is set or the 0x924B override is active; three calls in clubdeal; noun guessed"
}
```
