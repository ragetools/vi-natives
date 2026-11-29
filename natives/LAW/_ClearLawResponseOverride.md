---
ns: LAW
confidence: rage.tools estimate low
---
## _CLEAR_LAW_RESPONSE_OVERRIDE

```c
// 0xD5D7B19505934E00
void _CLEAR_LAW_RESPONSE_OVERRIDE();
```

## Research
```json
{
 "rva": "0x03E83070",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "LAW::_CLEAR_LAW_RESPONSE_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): thunk 0x142b18060 resets list head 0x1498f80b8 to its inline default 0x1498f80c0 (near the dispatch globals); scripts call it after location flag changes in law scripts; bracket CLEAR_ITEMSET..CLEAR_OVERRIDE_WEATHER; noun is a guess"
}
```
