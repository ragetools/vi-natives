---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_MELEE_MOVESET

```c
// 0xD97D0242193AB931
void _SET_PED_MELEE_MOVESET(Entity p0, float p1, unsigned int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD9CA0",
 "calls": 28,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_MELEE_MOVESET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,value cell,hash): melee component 0x2002a; FUN_140d5d4b0 stores a 16-byte value under the hash (FUN_140d5d4f0) and sets dirty bit 3; hashes 0x5891FDA9, 0xDD676155 unresolved; must sit between 0x4370 and 0x6891 in the melee run; the noun is guessed"
}
```
