---
ns: PED
aliases: ["_HAS_ANY_GROUP_MEMBERS"]
confidence: rage.tools estimate low
---
## _HAS_COMPANION_GROUP

```c
// 0xB35BDC5ED8786CF9
BOOL _HAS_COMPANION_GROUP(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCEC50",
 "calls": 178,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_HAS_COMPANION_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "ped -> component (slot 0xe) +0x680 handle resolved through the shared pool lookup FUN_1439a6a70, true when it resolves; scripts test it with IS_PED_GROUP_MEMBER of the player's group before re-grouping companions; noun is a guess"
}
```
