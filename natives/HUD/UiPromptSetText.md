---
ns: HUD
confidence: rage.tools exe-behaviour+list
---
## UI_PROMPT_SET_TEXT

```c
// 0x62CFE87AB90C8339
void UI_PROMPT_SET_TEXT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0450BFB0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(prompt, text hash): 140508ec0 -> 1422db6c0 builds the prompt's string at +0xb50 from the hash, marks it dirty and refreshes (14050ac40); native.ysc calls it straight after SET_CONTROL_ACTION with the builder's label argument; RDR2 name, last before SET_TRANSPORT_MODE"
}
```
