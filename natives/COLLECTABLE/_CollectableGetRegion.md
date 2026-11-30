---
ns: COLLECTABLE
aliases: ["_COLLECTABLE_GET_PICKUP_MODEL"]
confidence: rage.tools estimate low
---
## _COLLECTABLE_GET_REGION

```c
// 0x102D596C28D54642
int _COLLECTABLE_GET_REGION(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CCF280",
 "calls": 17,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "COLLECTABLE::_COLLECTABLE_GET_REGION",
 "estimate_confidence": "low",
 "estimate_evidence": "143ce9e20 resolves the collectable definition and returns its int field +0x44, -1 when missing; scripts filter collectables by it and feed it into a display struct next to _0xB1C45259EB284998."
}
```
