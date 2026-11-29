---
ns: PED
confidence: rage.tools estimate low
---
## _SET_NPC_TUNING_PRESET

```c
// 0xB51AA43C1C6F19CA
void _SET_NPC_TUNING_PRESET(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD74E0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PED::_SET_NPC_TUNING_PRESET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> 144bd7503 -> 144be27b0: binary search of the sorted 0x88-byte table 0x14a9e8a30 (count 0x14a9e8a38), stores the record in 0x146dd5860; 0xFE4B resets it to 0x14a9e8a40; called from club scripts with 0x3DC5E4F0 / 0xE0EC6EAA; noun guessed, sorts between 0xDAF0 and SET_PED_ACCURACY"
}
```
