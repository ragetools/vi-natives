---
ns: PLAYER
confidence: rage.tools estimate low
---
## _ATTACH_BLIP_TO_PLAYER_ACTION

```c
// 0xD53B89EF900F8F54
void _ATTACH_BLIP_TO_PLAYER_ACTION(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044FCB50",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_ATTACH_BLIP_TO_PLAYER_ACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, blip): local player ped +0x1090 component (FUN_145542460) -> record by hash in its map +0xB78 (FUN_142823ac0) -> FUN_142823070 adds the blip id to the record's list if absent; the remover is 0x6FB943AA32795E6E (FUN_142823240, handler 0x450a460); scripts call it when the blip exists; record noun guessed"
}
```
