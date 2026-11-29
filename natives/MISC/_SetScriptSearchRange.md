---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_SCRIPT_SEARCH_RANGE

```c
// 0x4216A58F72734BD2
void _SET_SCRIPT_SEARCH_RANGE(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C16020",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_SCRIPT_SEARCH_RANGE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (float r) -> 1435d53e0 stores r*r in global DAT_146b531f4 (default 4.0 = 2^2), read only by 14109e7b0 (decompile failed twice with I/O errors); script values 1.5 and 0.1; a squared distance threshold of unknown use; must sort between A639 and _SET_SECTION_FLAG_OF_COMPOUND"
}
```
