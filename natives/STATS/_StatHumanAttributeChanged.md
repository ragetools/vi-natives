---
ns: STATS
aliases: ["_STAT_CHARACTER_PROPERTY_EVENT"]
confidence: rage.tools estimate low
---
## _STAT_HUMAN_ATTRIBUTE_CHANGED

```c
// 0xEBAF6C9480F85AE3
void _STAT_HUMAN_ATTRIBUTE_CHANGED(int p0, Hash p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04463B50",
 "calls": 30,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "STATS::_STAT_HUMAN_ATTRIBUTE_CHANGED",
 "estimate_confidence": "low",
 "estimate_evidence": "Posts a 3-int stats event via 143336240; gamemodes calls it after _LOG_PLAYER_PROGRESS with (character p0.f_14, Hash weight/muscle/focus, new value). Noun picked to sort after HOBBY_END and before HUNTER."
}
```
