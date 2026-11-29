---
ns: PLAYER
aliases: ["_SET_PLAYER_LOCAL_ACCURACY_FLOOR_MODIFIER"]
confidence: rage.tools estimate low
---
## _SET_PLAYER_SHOT_INACCURACY_MODIFIER

```c
// 0x04319582B1596E77
void _SET_PLAYER_SHOT_INACCURACY_MODIFIER(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04508200",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_SHOT_INACCURACY_MODIFIER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player,float) -> FUN_144510550: player-info +0x1c0 = clamp(x,0,2); billionairewheelchairescape lerps it 0..0.25/1.0 from a sway value and sets 0 while the special ability is active (scripts print it as the old estimate _SET_PLAYER_LOCAL_ACCURACY_FLOOR_MODIFIER)"
}
```
