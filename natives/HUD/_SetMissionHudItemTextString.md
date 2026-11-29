---
ns: HUD
confidence: rage.tools exe-behaviour-medium
---
## _SET_MISSION_HUD_ITEM_TEXT_STRING

```c
// 0x42E150EA5A2EFDD7
void _SET_MISSION_HUD_ITEM_TEXT_STRING(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CD910",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(string) -> 1444cf360: script string -> atString (144fb5bf0), 1423966c0 mission HUD model string +0x150 (binding +0xb0); scripts call it with a string and 0xF485(0), or with 0 and 0xF485(label hash): the literal-text alternative of 0xF485's hash field"
}
```
