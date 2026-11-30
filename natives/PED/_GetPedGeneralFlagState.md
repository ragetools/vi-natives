---
ns: PED
aliases: ["_GET_PED_GLOBAL_FLAG"]
confidence: rage.tools estimate low
---
## _GET_PED_GENERAL_FLAG_STATE

```c
// 0xA037B6BDB9712179
BOOL _GET_PED_GENERAL_FLAG_STATE(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCC6A0",
 "calls": 16,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_GET_PED_GENERAL_FLAG_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "Tests bit in masks +0x2f8/+0x2fc of the same ped component, else a static default table; scripts pair it with setter 0x1E9DC3DD4AF70C88(player, 4, toggle, 0), flee-attribute style. Noun a guess."
}
```
