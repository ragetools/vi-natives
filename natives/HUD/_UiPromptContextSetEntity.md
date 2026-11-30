---
ns: HUD
aliases: ["_UI_PROMPT_CONTEXT_SET_VOLUME"]
confidence: rage.tools exe-ghidra-medium
---
## _UI_PROMPT_CONTEXT_SET_ENTITY

```c
// 0x998BDC41B2EF8BF9
void _UI_PROMPT_CONTEXT_SET_ENTITY(Prompt p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0450AD20",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Resolves an entity ref and stores it with a zero offset in the prompt context (+0x50 block, same writer as CONTEXT_SET_POINT); it sits first in the region, so ..._SET_VOLUME would break the order before SET_POINT."
}
```
