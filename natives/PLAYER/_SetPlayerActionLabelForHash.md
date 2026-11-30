---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_LABEL_FOR_HASH

```c
// 0x1932244C80CF42D2
void _SET_PLAYER_ACTION_LABEL_FOR_HASH(int p0, Any p1, int p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x045071F0",
 "calls": 18,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_LABEL_FOR_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1445118b0: on the class-0xD5CBB7E8 action, when the hash is nonzero copies the localized text (string helper shared with _BLIP_SET_TEXT) into queued command 0x146625ae0 {text, hash, int}; scripts pass CREATE_LOCALIZED_TEXT, Hash(\"group\"), 0"
}
```
