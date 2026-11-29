---
ns: CUTSCENE
confidence: rage.tools estimate low
---
## IS_CUTSCENE_PLAYING

```c
// 0x5729033625EDA6F2
BOOL IS_CUTSCENE_PLAYING();
```

## Return value

## Research
```json
{
 "rva": "0x04BF56C0",
 "calls": 36,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "CUTSCENE::IS_CUTSCENE_PLAYING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 141d7b350: same precondition as the anim-scene natives (141d7b380), then a typed registry query with type id DAT_148002edc (beside the anim-scene map 0x148002eb8) -> 145171f20; scripts skip UI when it, IS_SCREEN_FADED_OUT or player death is true; the name is a guess that fits the bracket"
}
```
