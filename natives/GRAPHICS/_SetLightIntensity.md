---
ns: GRAPHICS
confidence: rage.tools exe-behaviour-medium
---
## _SET_LIGHT_INTENSITY

```c
// 0x30C8ED8D2018A988
void _SET_LIGHT_INTENSITY(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045069E0",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(light,float) -> FUN_1445123f0: entry +0x48, dirty +0x81; value = preset brightness (0x97A19F4DC914609B of the preset 0x4433B5071F5FDAB2 returns) x slider percent/100, scaled by 0x0C1B/0xB2CA when 0xE3CE flags it"
}
```
