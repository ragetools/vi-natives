---
ns: PED
aliases: ["IS_CONVERSATION_PED_DEAD", "_IS_COVERED_IN_BLOOD"]
confidence: rage.tools estimate low
---
## _IS_DIRTY

```c
// 0x97604F3347D5F23A
BOOL _IS_DIRTY(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCF6C0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_DIRTY",
 "estimate_confidence": "low",
 "estimate_evidence": "ped -> weighted count of ped decals kinds 0x10010/0x10020/0x10040 >= DAT_14aaf40d4; discoverables ORs it with 0xE63EAC6E775AA9B4 and 0x20FE5344A5BD5052 for an appearance comment; which dirt kind is a guess",
 "scripthook_vi_guess": "IS_CONVERSATION_PED_DEAD",
 "scripthook_vi_confidence": "inferred-medium"
}
```
