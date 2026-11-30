---
ns: MISC
confidence: rage.tools estimate low
---
## _CONNECT_ID_TO_PRIMARY_GUID

```c
// 0x161F03958F48C2E0
void _CONNECT_ID_TO_PRIMARY_GUID(int p0, int p1, int p2, int p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x04A7FF40",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "MISC::_CONNECT_ID_TO_PRIMARY_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "144aba910 finds or adds the id's slot in the same 0x290-stride table as 0x18F2 (144abad60) and inserts a 16-byte value split into four ints into its hash map; gamemodes feeds it from an iterator."
}
```
