---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _MOVE_PERSCHAR_SLOT

```c
// 0xD6D2DC0371BFC197
BOOL _MOVE_PERSCHAR_SLOT(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8E6B0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PERSCHAR::_MOVE_PERSCHAR_SLOT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (perschar hash, slot a, slot b), slots < 0x17 and a != b: swaps two 0x58-byte slots at +0x68 of the 0x948-byte perschar record (DAT_1478aba10); script passes the jason/lucia player hashes; sorts before NUM_CRIMES_SUPPRESSED"
}
```
