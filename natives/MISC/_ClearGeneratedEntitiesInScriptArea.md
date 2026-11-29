---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_GENERATED_ENTITIES_IN_SCRIPT_AREA

```c
// 0x3CF6F9E680CEF858
void _CLEAR_GENERATED_ENTITIES_IN_SCRIPT_AREA(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC7AA0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_GENERATED_ENTITIES_IN_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (script area hash) -> 144bee920: area from DAT_14ab5d238/240 (14019bad0), then 141b45050 on the population globals DAT_14a9ec910/920 with a predicate (144bee970) that tests positions against the area shape vfunc +0x40; billionairepenthouse calls it right before _CLEAR_VOLUME_AREA on the same area; bracket CLEAR_FLOATING_HELP..CLEAR_INPUT"
}
```
