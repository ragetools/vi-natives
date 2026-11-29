---
ns: AUDIO
confidence: rage.tools estimate low
---
## _REMOVE_AUDIO_ITEM_OVERRIDE

```c
// 0xBF1F301F1932F48A
void _REMOVE_AUDIO_ITEM_OVERRIDE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF7CA0",
 "calls": 54,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "AUDIO::_REMOVE_AUDIO_ITEM_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 144c04830 -> 142f72e20(hash, hash): lookup in a second map of the same manager (0x147efe980, 0x190-byte groups); first arg often 0x571BDCE9; used with ITEMDATABASE and room keys"
}
```
