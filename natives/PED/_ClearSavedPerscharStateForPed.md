---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAR_SAVED_PERSCHAR_STATE_FOR_PED

```c
// 0xEB0E902B3EDC3D5C
void _CLEAR_SAVED_PERSCHAR_STATE_FOR_PED(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC88E0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_SAVED_PERSCHAR_STATE_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> comp FUN_144e59150 +0x58 -> perschar id, FUN_1427c8790 valid, FUN_142778c20 zeroes 0x8b0..0x8e1 of its record in the persistent-character table DAT_1478aba10; script then sets armour 'standard_player_armour' and props; sorts after CLEAR_RAGDOLL_BLOCKING_FLAGS, before 0x0858 and the clones"
}
```
