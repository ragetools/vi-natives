---
ns: MISC
aliases: ["_GET_LEVELS_OF_TERRITORY"]
confidence: rage.tools estimate low
---
## _GET_LEVEL_LIST_OF_COMPOUND

```c
// 0x42941DA5FAB0C91A
Entity _GET_LEVEL_LIST_OF_COMPOUND(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0B730",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "MISC::_GET_LEVEL_LIST_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "Record lookup (142af84b0, shared with 0x6A19) returns a 2-cell array view {+0xc0 pointer, ushort count +0xc8, element size 0x1c}; scripts loop the 28-byte entries. 0x6A19 indexes the same record by a faction hash; noun guessed."
}
```
