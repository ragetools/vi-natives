---
ns: MISC
aliases: ["_SET_OPTION_TAGS_DISABLED"]
confidence: rage.tools estimate low
---
## _DISABLE_HASH_LIST

```c
// 0x95B2FC8B4221753B
void _DISABLE_HASH_LIST(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C177B0",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_DISABLE_HASH_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "Twin of 0x3A5F through the same 144c192e0 with the arrays swapped: each hash written to manager DAT_14aae3828 with enabled=0; gamemodes passes hash arrays with mask 1 or 2"
}
```
