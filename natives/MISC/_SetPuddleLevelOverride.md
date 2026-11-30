---
ns: MISC
aliases: ["_SET_RAIN_PUDDLE_LEVEL_OVERRIDE"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_PUDDLE_LEVEL_OVERRIDE

```c
// 0x6A9F030D8D984D25
void _SET_PUDDLE_LEVEL_OVERRIDE(float level);
```

## Parameters
* **level**:

## Research
```json
{
 "rva": "0x03E913A0",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Stores the float at 0x14ab46414, which the wetness update uses in place of the computed slow wetness level when >= 0; weather script calls it beside SET_RAIN with the same value (0.6/1.0), getaway script sets 0. Must sort before SET_RAIN.",
 "estimate": "MISC::_SET_RAIN_PUDDLE_LEVEL_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (float) -> void: 143e95940 stores 0x14ab46414; 140d74d60 uses it instead of the computed slow wetness level 0x14ab4622c whenever it is >= 0 (0x14ab46410 does the same for wetness 0x14ab46220); scripts pass 1.0, 0.6, 0; puddle is the model's word; SET_RAIN_ sorts before SET_RAIN"
}
```
