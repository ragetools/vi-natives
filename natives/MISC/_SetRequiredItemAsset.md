---
ns: MISC
aliases: ["_PRELOAD_ITEM_ASSET"]
confidence: rage.tools estimate low
---
## _SET_REQUIRED_ITEM_ASSET

```c
// 0x813BB26FB97959B2
void _SET_REQUIRED_ITEM_ASSET(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8C600",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_REQUIRED_ITEM_ASSET",
 "estimate_confidence": "low",
 "estimate_evidence": "Finds the item key in mod-item table DAT_14ab83eb8 else DAT_14a922f18 and requests its asset (143811fd0); shared.cs calls it for each key of a new set missing from the old set, the counterpart of _RELEASE_ITEM_ASSET."
}
```
