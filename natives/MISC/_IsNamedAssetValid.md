---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_NAMED_ASSET_VALID

```c
// 0x9C41AE345C272F36
BOOL _IS_NAMED_ASSET_VALID(Any p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8BFD0",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_IS_NAMED_ASSET_VALID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (12-byte script struct) -> bool: converts it (140b47170) and looks it up in a hash map under lock 0x147895a98, next to the outfit collection lock; script checks two such structs with it and with 0xFCB8DFE9665755DB"
}
```
