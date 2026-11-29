---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_GET_OWNED_SCOPES

```c
// 0xA7C8BB82E66EA20D
Entity _TAG_GET_OWNED_SCOPES();
```

## Return value

## Research
```json
{
 "rva": "0x04467370",
 "calls": 8,
 "arg_cells": 0,
 "return_cells": 2,
 "estimate": "SCRIPT::_TAG_GET_OWNED_SCOPES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> span: 144473750 -> 142a10960 returns the current script record's array at +0x40; scripts iterate it to find the entry after a stored hash (p0->f_3C) and switch to it; noun a guess, sibling of 0xA651"
}
```
