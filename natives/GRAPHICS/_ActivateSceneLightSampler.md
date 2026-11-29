---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _ACTIVATE_SCENE_LIGHT_SAMPLER

```c
// 0x8A1A5522F534D835
void _ACTIVATE_SCENE_LIGHT_SAMPLER();
```

## Research
```json
{
 "rva": "0x044FBBD0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "GRAPHICS::_ACTIVATE_SCENE_LIGHT_SAMPLER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): FUN_14451d040 on DAT_14a02d000: unless its state is 2, sets it to 1, registers 0x8A2DC969 (FUN_142361f10) and sets a byte flag (FUN_1433777c0(1)); 0x1136 adds entries to the same object and 0xE8F471CCECC1DDA3 returns an RGB per entry that scripts turn into hue/value; must sort after ACTIVATE_PHYSICS; words guessed"
}
```
