---
ns: MISC
aliases: ["_SET_LOCATION_FLAG_OF_COMPOUND"]
confidence: rage.tools estimate low
---
## _SET_MAP_LOCATION_FLAG_OF_COMPOUND

```c
// 0xA07CFB5742F38176
void _SET_MAP_LOCATION_FLAG_OF_COMPOUND(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C15880",
 "calls": 14,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_SET_MAP_LOCATION_FLAG_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "sets/clears bit flag of the compound record bitset +0x20; for flags 1..5 also sets/clears a mapped flag on the location record found by hash and notifies its manager; scripts guard with 0xF526872B(c,2)"
}
```
