---
ns: MISC
aliases: ["_GET_VALID_TARGET_COUNT_OF_TERRITORY"]
confidence: rage.tools estimate low
---
## _GET_UNRESOLVED_TARGET_COUNT_OF_COMPOUND

```c
// 0xA41BBA6BCF0EC57E
Hash _GET_UNRESOLVED_TARGET_COUNT_OF_COMPOUND(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0CAE0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_UNRESOLVED_TARGET_COUNT_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "(compound hash) -> ushort +0xb8 of the compound record, the count of the 0xEA6B array. A shared faction routine returns early when it is non-zero. Noun is a guess forced by the order window."
}
```
