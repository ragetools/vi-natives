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
 "estimate_evidence": "confidence:low: (perschar hash, outfit hash, int) -> void: 1427c4f50 finds the perschar record (DAT_1478aba10) and its outfit entry (list +0x10, 16-byte entries keyed by outfit) and stores the int at +0xc; scripts call it after _SET_HANDLE_OF_PERSCHAR_OUTFIT with 0, or with an enum value looked up from hash 0xCBE62F7C; the word is a guess"
}
```
