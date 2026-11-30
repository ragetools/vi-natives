---
ns: OBJECT
aliases: ["_IS_PROP_STORAGE_OCCUPIED"]
confidence: rage.tools estimate low
---
## _IS_PROP_STORAGE_BUSY

```c
// 0xFEF0D2BC94A9ADF9
BOOL _IS_PROP_STORAGE_BUSY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C14330",
 "calls": 29,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "OBJECT::_IS_PROP_STORAGE_BUSY",
 "estimate_confidence": "low",
 "estimate_evidence": "Entity -> component 140d23460, then 141745bf0: true when any of its lists (+0x24/+0x28 items with a live handle, +0x34, +0x44) is non-empty; scripts test it before 0x4CE7 and 0x99AA."
}
```
