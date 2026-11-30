---
ns: PLAYER
aliases: ["_PLAYER_REDUCE_THRESHOLD_BY_PERCENT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _PLAYER_SET_BREATH_PERCENT_REMAINING

```c
// 0x16CA1E254AE061BD
void _PLAYER_SET_BREATH_PERCENT_REMAINING(Player player, float percent);
```

## Parameters
* **player**:
* **percent**:

## Research
```json
{
 "rva": "0x04504530",
 "calls": 25,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "For 0..100 writes cap*(1-pct/100) to component 0x1a +0x5F14, cap from blackboard float 0x34A148D8*60 or a stamina-scaled default; scripts set that blackboard to 30 and pass 100 in diving/boat code. Breath noun is a guess. | third blind reading agrees: _PLAYER_SET_UNDERWATER_BREATH_PERCENT_REMAINING"
}
```
