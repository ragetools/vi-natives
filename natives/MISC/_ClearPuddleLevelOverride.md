---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_PUDDLE_LEVEL_OVERRIDE

```c
// 0x3A56D3FE817FF82F
void _CLEAR_PUDDLE_LEVEL_OVERRIDE();
```

## Research
```json
{
 "rva": "0x03E831B0",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_PUDDLE_LEVEL_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): 0x143eb8720 writes -0.01 (unset) to 0x14ab46414, the value 0x6A9F030D8D984D25 (estimate SET_PUDDLE_LEVEL) sets right after SET_RAIN(0.6/1.0); weather reader 0x140d74d60 uses it only when >= 0; puddle is the estimate's word"
}
```
