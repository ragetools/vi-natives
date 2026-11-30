---
ns: PED
aliases: ["_GET_PED_PAIRED_ENTITY"]
confidence: rage.tools estimate low
---
## _GET_PED_OWNING_AI_GROUP

```c
// 0x9272C400555EBD7D
Entity _GET_PED_OWNING_AI_GROUP(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF4750",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "PED::_GET_PED_OWNING_AI_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "Scans pool DAT_14aa552d8 (the objects 0x9E92 creates) for a live one whose member list holds the ped and returns its 2-cell handle +0x1C8; scripts pass it to 0x4209 (valid), 0xBD6E and 0xEC9C on PLAYER_PED_ID"
}
```
