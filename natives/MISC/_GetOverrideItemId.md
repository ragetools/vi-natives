---
ns: MISC
aliases: ["GET_OWNER_OF_SCRIPT_ENTITY"]
confidence: rage.tools estimate low
---
## _GET_OVERRIDE_ITEM_ID

```c
// 0x144D456E691F7AD6
Any _GET_OVERRIDE_ITEM_ID(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0BD90",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_OVERRIDE_ITEM_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "Binary-searches a global table (+0x370 entries, +0x378 count, via 1400ff550 shared with _GET_OBJECT_ITEM_HASH/GET_ITEM_INTERACTION_ITEM_ID) for the 64-bit id and returns the entry's +0xb0 mapping, or 0 when none or equal to the input. Noun guessed."
}
```
