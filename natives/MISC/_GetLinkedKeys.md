---
ns: MISC
aliases: ["_GET_LOCATION_COORDS"]
confidence: rage.tools estimate low
---
## _GET_LINKED_KEYS

```c
// 0x3B9F6C4A576A5640
Entity _GET_LINKED_KEYS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD23C0",
 "calls": 11,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "MISC::_GET_LINKED_KEYS",
 "estimate_confidence": "low",
 "estimate_evidence": "Binary-searches the +0x90 index of singleton DAT_1492dfb80 (same index _GET_LOCATION_BLIP_COORDS uses) and returns a span {ptr, count, stride 4} of u32 hashes; scripts test count>0 and take element 0. Noun guessed."
}
```
