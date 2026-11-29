---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_LIGHT_PRESET_NAME

```c
// 0x8869149D210074DD
int _GET_LIGHT_PRESET_NAME(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x045004A0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_LIGHT_PRESET_NAME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (preset u8) -> int: FUN_144517660 = light preset table entry +4; gamemodes feeds it to the localized text constructor 0x2383CE86E9D52467 (falls back to label 0x803AC9A9 when 0): the preset display-name label"
}
```
