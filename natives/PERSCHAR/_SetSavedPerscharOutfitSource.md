---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _SET_SAVED_PERSCHAR_OUTFIT_SOURCE

```c
// 0x5DEA1F1A979DE4FB
void _SET_SAVED_PERSCHAR_OUTFIT_SOURCE(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03E91590",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PERSCHAR::_SET_SAVED_PERSCHAR_OUTFIT_SOURCE",
 "estimate_confidence": "low",
 "estimate_evidence": "Binary-searches the perschar table 0x1478aba10 by hash, then its outfit list (+0x10, 16-byte entries) by outfit hash and writes the int at entry+0xc; scripts pass 0 right after _SET_HANDLE_OF_PERSCHAR_OUTFIT and 0xF33E (which writes +0x8)."
}
```
