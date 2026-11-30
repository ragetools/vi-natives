---
ns: PED
aliases: ["_IS_ANIMAL_SKINNED"]
confidence: rage.tools estimate low
---
## _IS_BLOODY

```c
// 0xE63EAC6E775AA9B4
BOOL _IS_BLOODY(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCF4C0",
 "calls": 29,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_BLOODY",
 "estimate_confidence": "low",
 "estimate_evidence": "ped -> weighted count of ped decals kinds 0x12/0x22/0x42 (excluding 8) >= DAT_14aaf40b4; sibling of 0x20FE5344A5BD5052 (0x14/0x24/0x44) and 0x97604F3347D5F23A; used next to wetness and drunkness for dialogue; window forbids _IS_ANIMAL_SKINNED"
}
```
