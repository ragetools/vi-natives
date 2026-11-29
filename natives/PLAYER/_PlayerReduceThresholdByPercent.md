---
ns: PLAYER
confidence: rage.tools estimate low
---
## _PLAYER_REDUCE_THRESHOLD_BY_PERCENT

```c
// 0x16CA1E254AE061BD
void _PLAYER_REDUCE_THRESHOLD_BY_PERCENT(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04504530",
 "calls": 25,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_PLAYER_REDUCE_THRESHOLD_BY_PERCENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, float 0..100): FUN_144514ae0 writes base*(1 - pct/100) to decision-maker component (FUN_144fdf400) +0x5F14, base = FUN_140a78f00(ped) (ped blackboard float 0x34A148D8 default 20, or a weapon-info derived value); scripts pass 100 or 70..90 picked by a type hash after setting blackboard 0x34A148D8 to 30; what the threshold governs is unknown; must sort between PLAYER_PED_ID "
}
```
