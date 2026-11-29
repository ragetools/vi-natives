---
ns: HUD
confidence: rage.tools exe-behaviour+list-medium
---
## UI_PROMPT_SET_TAG

```c
// 0xD1E3705136AD7FE8
void UI_PROMPT_SET_TAG(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0450BF60",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(prompt, u64): 140508db0 stores the 64-bit value at prompt +0xbd0 and marks +0x124 bit 1 dirty; native.ysc passes def+0x28 when non-zero; between STANDARDIZED_HOLD_MODE and SET_TEXT (0x62CF) the RDR2 choices are SET_TAG and the SET_TARGET_MODE family (floats/entity), so TAG"
}
```
