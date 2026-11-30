---
ns: MISC
aliases: ["_GET_NUMBER_OF_ENTRY_POINTS_OF_TERRITORY"]
confidence: rage.tools estimate low
---
## _GET_NUMBER_OF_ENTRIES_IN_COMPOUND

```c
// 0x3A0AF4C29C855645
int _GET_NUMBER_OF_ENTRIES_IN_COMPOUND(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0BB60",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_NUMBER_OF_ENTRIES_IN_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "Compound record (142ace490, 0xA0-byte swiss-table entries) int +0x6c, the count of the 16-byte position array at +0x70; the caller loops 0..count-1. ENTRY is a guess for what the positions are."
}
```
