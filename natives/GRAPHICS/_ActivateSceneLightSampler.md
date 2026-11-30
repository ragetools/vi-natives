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
 "estimate_evidence": "FUN_14451d040 on object 0x14a02d000: if idle sets state 1, registers id 0x8A2DC969 in a request list (FUN_142361f10) and raises a per-frame flag; the same object holds the sample list 0x11368BCD allocates from; called once at mode setup."
}
```
