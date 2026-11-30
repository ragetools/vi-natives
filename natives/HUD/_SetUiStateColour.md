---
ns: HUD
aliases: ["_SET_UI_WANTED_COLOUR"]
confidence: rage.tools estimate low
---
## _SET_UI_STATE_COLOUR

```c
// 0x971B9E922E84EFBD
void _SET_UI_STATE_COLOUR(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF9650",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_UI_STATE_COLOUR",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash) stored at DAT_14ab73228+0x312c; shared.cs passes Hash(\"red\")/\"white\"/\"gray\" from the incident state switch; same struct as BCE5 (+0x3128) and A620 (+0x311c); noun guessed"
}
```
