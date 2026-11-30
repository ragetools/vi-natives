---
ns: MISC
aliases: ["_GET_UNITS_OF_TERRITORY"]
confidence: rage.tools estimate low
---
## _GET_UNITS_OF_COMPOUND

```c
// 0xAC82BA573EF4F584
Entity _GET_UNITS_OF_COMPOUND(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0CA80",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "MISC::_GET_UNITS_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "(compound hash) -> 2-cell array view {pointer +0xa0, ushort count +0xa8, element size 0x10} of the compound record. Scripts iterate it when _IS_STATE_FLAG_OF_COMPOUND_SET(c, 2 or 4) is false. Noun is a guess."
}
```
