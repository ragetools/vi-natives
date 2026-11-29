---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_ALL_EVENT_FLAGS_OF_COMPOUND

```c
// 0xAFEF6B9511D9DE3A
void _CLEAR_ALL_EVENT_FLAGS_OF_COMPOUND(int p0);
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
 "estimate": "MISC::_CLEAR_ALL_EVENT_FLAGS_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash) -> thunk 142afaa70 zeroes the bitset +0x24 of the compound record (142ace490); its per-bit setter 142afaa00 is reached from 0xE34666972583A6E1 (compound, bit 1..6, BOOL), which scripts call beside _TRIGGER_MUSIC_EVENT_WITH_HASH; called at compound script start; EVENT is a guess"
}
```
