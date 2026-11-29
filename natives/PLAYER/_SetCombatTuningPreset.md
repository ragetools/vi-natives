---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_COMBAT_TUNING_PRESET

```c
// 0xBC6E96708F707FD3
void _SET_COMBAT_TUNING_PRESET(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04506D90",
 "calls": 75,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_COMBAT_TUNING_PRESET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low,order: (hash) -> FUN_1445121a0: FUN_14194c380(DAT_149e256f0, current script thread, hash) keeps one {thread,hash} entry per script at +0xa8/+0xac/+0xb0; a hash found in the sorted 48-byte table 0x14926a5a8 is stored, 0 or an unknown hash removes the entry; DAT_149e256f0 is read by the 0x143b2..0x143b4 code that the rva neighbour SET_AI_WEAPON_DAMAGE_MODIFIER calls into; calls pass 0"
}
```
