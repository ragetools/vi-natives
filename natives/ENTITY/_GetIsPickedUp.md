---
ns: ENTITY
aliases: ["_GET_IS_FIXED_IN_PLACE"]
confidence: rage.tools estimate low
---
## _GET_IS_PICKED_UP

```c
// 0x57979A4864FDF531
BOOL _GET_IS_PICKED_UP(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0B370",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_IS_PICKED_UP",
 "estimate_confidence": "low",
 "estimate_evidence": "Dynamic entity: true if entity +0x37 bit 0, or 144ef4040 (+0xb0 bit 0, ped comp +0x10 bit 1, vehicle comp +0x6a0 bit 4, object comp +0x10 bit 0), or object comp +0x14. Script returns early on a carriable when true; noun guessed."
}
```
