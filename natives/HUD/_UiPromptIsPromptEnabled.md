---
ns: HUD
aliases: ["_UI_PROMPT_IS_ENABLED"]
confidence: rage.tools exe-behaviour-medium
---
## _UI_PROMPT_IS_PROMPT_ENABLED

```c
// 0x4A7480D7F2FF1220
BOOL _UI_PROMPT_IS_PROMPT_ENABLED(Prompt p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0450B0A0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(prompt) -> bool: returns bit 0 of prompt +0xc0, the bit _UI_PROMPT_SET_ENABLED writes (14450c770 -> 140508870, bit index 0 of the +0xc0 bitset); UI_PROMPT_IS_ENABLED would not sort between IS_PRESSED and IS_VALID, hence the extra word"
}
```
