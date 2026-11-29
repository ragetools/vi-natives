---
ns: HUD
confidence: rage.tools estimate low
---
## _UI_PROMPT_RESET_FILTERS

```c
// 0x85A10BF3EBDBDE7A
void _UI_PROMPT_RESET_FILTERS();
```

## Research
```json
{
 "rva": "0x0450B6D0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "HUD::_UI_PROMPT_RESET_FILTERS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): 14582e9d0 releases every entry of DAT_147bc4780 (count 477c) and frees DAT_147bc4790 (12-byte entries); sibling of 0x2770 (reader FUN_140670f20 walks both lists); after 0x2770 in the IS_VALID..SET_ALLOWED_ACTION bracket; words guessed"
}
```
