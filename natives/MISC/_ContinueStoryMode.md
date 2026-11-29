---
ns: MISC
confidence: rage.tools estimate low
---
## _CONTINUE_STORY_MODE

```c
// 0x5A927AB28C7653A7
void _CONTINUE_STORY_MODE();
```

## Research
```json
{
 "rva": "0x03CCF820",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MISC::_CONTINUE_STORY_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): builds an argument map {\"mode\" 0x68155C83 = \"Story000\" (string 0x1467896cc)} and hands it with program hash 0x5B5EEFFE \"story000\" to launcher FUN_142931c20 of manager DAT_147bb4f18; called only from story000 and one shared script; bracket after the active-hash natives and before _CONVERT_DAY_FRACTION_TO_TIME; the verb is a guess"
}
```
