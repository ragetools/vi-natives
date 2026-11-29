---
ns: MISC
confidence: rage.tools estimate low
---
## _RECORD_PRESET_STATE

```c
// 0xDC95BE71AF6F1D75
void _RECORD_PRESET_STATE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8C980",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_RECORD_PRESET_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, int) -> 142b271d0(hash, value, 1, 1): table DAT_14a922f00 keyed by hash (0x290 groups), inner map keyed by the int, picks field +8 and applies the list via 142b26940; scripts pass \"cop\" 0xA49E591C and 0xD6D9FDF8 with 2/3, 0x92D905B6 with 13; words guessed"
}
```
