---
ns: PLAYER
confidence: rage.tools estimate low
---
## _HOLD_INTERACTION_CLEAR

```c
// 0xD54B365970D5FA20
void _HOLD_INTERACTION_CLEAR(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x045027F0",
 "calls": 98,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_HOLD_INTERACTION_CLEAR",
 "estimate_confidence": "low",
 "estimate_evidence": "(interaction) -> clears bit 2 (&0xFB) of +0x8C of the interaction (class 0xD5CBB7E8); counterpart of 0x5CFF right after, which sets it; called before func_030D64 on slot 2/3/12. Meaning of bit 2 unknown."
}
```
