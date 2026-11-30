---
ns: MISC
aliases: ["_SET_PROPERTY_FLAGS_OF_COMPOUND"]
confidence: rage.tools estimate low
---
## _SET_SAVED_BITS_OF_COMPOUND

```c
// 0x3DC7ED18A4717EB2
void _SET_SAVED_BITS_OF_COMPOUND(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C15E20",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_SAVED_BITS_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "compound record (142afa5f0) +0x60 = -BOOL, all bits of the bitset 0x1BBE sets one at a time; scripts clear it (0) in object methods, set it (1) when no index"
}
```
