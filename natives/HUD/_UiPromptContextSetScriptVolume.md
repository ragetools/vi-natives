---
ns: HUD
confidence: rage.tools exe-behaviour-medium
---
## _UI_PROMPT_CONTEXT_SET_SCRIPT_VOLUME

```c
// 0x6E28700287481862
void _UI_PROMPT_CONTEXT_SET_SCRIPT_VOLUME(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0450AE30",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(prompt, volume) -> FUN_14450cb90: prompt object FUN_1429e8d30, volume checked (FUN_140c9da50) and resolved (FUN_1415a98f0, the volume resolver), stored with FUN_142238940(prompt+0x50, volume); native.cs calls it after _UI_PROMPT_REGISTER_BEGIN; sorts between _UI_PROMPT_CONTEXT_SET_RADIUS and _UI_PROMPT_DELETE, where RDR2's UIPROMPT_CONTEXT_SET_VOLUME fits, but that name is taken by 0x998BDC41B2EF"
}
```
