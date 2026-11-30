---
ns: PLAYER
aliases: ["_SET_PLAYER_DEAD_EYE_AURA_BY_HASH"]
confidence: rage.tools exe-ghidra-medium
---
## _OVERRIDE_SPECIAL_FOCUS_PRESET_FOR_PED

```c
// 0xD7A5B49889717E51
void _OVERRIDE_SPECIAL_FOCUS_PRESET_FOR_PED(Ped p0, int slot, Hash preset);
```

## Parameters
* **p0**:
* **slot**:
* **preset**:

## Research
```json
{
 "rva": "0x04504290",
 "calls": 5,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Writes the hash to +0xd4 of the ped's special-ability slot (+0x70 + slot*8 of the ability component); values include mission_bilfinale_specialfocus, cleared with 0 for slots 0 and 1.",
 "estimate": "PLAYER::_OVERRIDE_SPECIAL_FOCUS_PRESET_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped CPed, slot 0/1, hash) -> void: FUN_144514df0 writes the hash to +0xd4 of slot object FUN_141248370(ped) +0x70 + slot*8; values include 0xEE2A3FB8 \"mission_bilfinale_specialfocus\", 0x93E46DCC/0xAB444046 per slot, 0 to clear; the out files print it as the old estimate _SET_PLAYER_DEAD_EYE_AURA_BY_HASH, which cannot sort here; 0xFBAE uses the same slots"
}
```
