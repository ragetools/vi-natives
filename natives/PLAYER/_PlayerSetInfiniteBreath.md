---
ns: PLAYER
aliases: ["_PLAYER_SET_DECISION_MAKER_FLAG"]
confidence: rage.tools estimate low
---
## _PLAYER_SET_INFINITE_BREATH

```c
// 0xF646A4510EBC893F
void _PLAYER_SET_INFINITE_BREATH(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04504580",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_PLAYER_SET_INFINITE_BREATH",
 "estimate_confidence": "low",
 "estimate_evidence": "Writes the bool to byte +0x5f24 of the same component 0x1a whose +0x5F14 0x16CA sets; six calls in coastguardraid, cleared to 0 for both players at cleanup; the flag's meaning is a guess."
}
```
