---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _REQUEST_OUTFIT_FOR_PED_FROM_KIT

```c
// 0xAAB1DA038E5C18C0
Any _REQUEST_OUTFIT_FOR_PED_FROM_KIT(Entity p0, int p1, int p2, Any p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x03E8F570",
 "calls": 2,
 "arg_cells": 6,
 "return_cells": 1,
 "evidence": "(ped, kit hash, kit item hash, cancel token, caller line) -> Task: resolves CPed, body type from model +0x60 (142799490), the same kit lookups and key as 0x3917, appends the ped's appearance layers (1450a16e0 +0x154/+0x300 via 143997e50) as _REQUEST_OUTFIT_FROM_PED does, map 0x1498f77e8; native.cs uses it unless the ped is player_jason or player_lucia"
}
```
