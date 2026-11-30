---
ns: HUD
aliases: ["_UI_PROMPT_REGISTER_END"]
confidence: rage.tools exe-behaviour-medium
---
## _UI_PROMPT_END_REGISTRATION

```c
// 0x5DD527460855D969
void _UI_PROMPT_END_REGISTRATION(Prompt p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x0450AED0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(prompt): 1429e8d30 resolves the prompt (class 0x658af017), 14050a080 appends it to manager DAT_149e25800 list +0x128 unless +0xc7c bit 3; the last call of native.ysc's prompt builder after _UI_PROMPT_REGISTER_BEGIN and every setter (RDR2 REGISTER_END's role); REGISTER_END does not sort between DELETE and HAS_HOLD_MODE_COMPLETED, so the word is new"
}
```
