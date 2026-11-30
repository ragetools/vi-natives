---
ns: ENTITY
aliases: ["_REGISTER_ENTITY_FOCUS_TARGET"]
confidence: rage.tools estimate low
---
## _REGISTER_ENTITY_HANDLE_FROM_STRUCT

```c
// 0x11FC6C41BCF22916
Hash _REGISTER_ENTITY_HANDLE_FROM_STRUCT(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04504990",
 "calls": 33,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "ENTITY::_REGISTER_ENTITY_HANDLE_FROM_STRUCT",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_145e53bb0 builds the kind-4 entity descriptor (FUN_145224aa0) from struct f_0, copies int fields f_10/f_14 and a flag, registers via FUN_140ae5f50 and returns the id; scripts store it beside the 0x2C9D focus id."
}
```
