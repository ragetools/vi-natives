---
ns: GRAPHICS
aliases: ["_GET_RAW_LIGHT_PRESET"]
confidence: rage.tools estimate low
---
## _GET_PRESET_INDEX_OF_LIGHT

```c
// 0x4433B5071F5FDAB2
BOOL _GET_PRESET_INDEX_OF_LIGHT(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04501640",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "GRAPHICS::_GET_PRESET_INDEX_OF_LIGHT",
 "estimate_confidence": "low",
 "estimate_evidence": "returns byte +0x44 of light record index (stride 0x90) in DAT_14a02d000+0x28; gamemodes light editor UI passes it to preset getters and displays it"
}
```
