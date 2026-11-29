---
ns: MAP
confidence: rage.tools exe-behaviour-medium
---
## _BLIP_SET_TEXT

```c
// 0x6D506409F43F5177
void _BLIP_SET_TEXT(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044BC6E0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(blip, text object); handler marks the 2-cell script object in the script heap (DAT_14abce178 range) and calls 1444f85e0; scripts pass a localized text built by 0x2383CE86E9D52467 after DOES_BLIP_EXIST; sorts after _BLIP_SET_STYLE and 0xDDBB343E2839E45E"
}
```
