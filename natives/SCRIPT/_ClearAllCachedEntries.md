---
ns: SCRIPT
aliases: ["CLEAR_ALL_INCIDENTS"]
confidence: rage.tools estimate low
---
## _CLEAR_ALL_CACHED_ENTRIES

```c
// 0x9C98EADF5915924A
void _CLEAR_ALL_CACHED_ENTRIES();
```

## Research
```json
{
 "rva": "0x03E82F00",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "SCRIPT::_CLEAR_ALL_CACHED_ENTRIES",
 "estimate_confidence": "low",
 "estimate_evidence": "() frees every node of two global hash maps (0x1498f7840 and 0x1498f7858) and zeroes their counts; one call in a storyhubs cleanup method; sorts before CLEAR_AREA"
}
```
