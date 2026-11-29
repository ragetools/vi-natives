---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_LABEL_FOR_HASH

```c
// 0x1932244C80CF42D2
void _SET_PLAYER_ACTION_LABEL_FOR_HASH(int p0, Any* p1, int p2, int p3);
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
 "estimate_evidence": "confidence:low: (interaction, string, hash, int) -> FUN_1445118b0: class 0xD5CBB7E8 object; when the hash is non-zero copies the string (FUN_142055010, strlen) into a queued command (vtable 0x146625ae0) with the hash and the int on DAT_14a9b3e18 (FUN_14186a560); strings from the text formatter 0x2383CE86E9D52467, hashes 0x20642A65/0xD197DEB2; sibling of the label setter 0xDA93 (vtable 0x146625a50)"
}
```
