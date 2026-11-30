---
ns: MISC
aliases: ["_CLEAR_ALL_EVENT_FLAGS_OF_COMPOUND"]
confidence: rage.tools estimate low
---
## _CLEAR_COMPOUND_EVENT_FLAGS

```c
// 0xAFEF6B9511D9DE3A
void _CLEAR_COMPOUND_EVENT_FLAGS(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C06060",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_COMPOUND_EVENT_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "(compound): zeroes the 32-bit bitset at +0x24 of the compound runtime record (142ace480). One script call at the start of a compound state."
}
```
