---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_SCRIPTED_ENVIRONMENT_MODIFIER_BLEND

```c
// 0xB95D6C052D41C9D1
void _SET_SCRIPTED_ENVIRONMENT_MODIFIER_BLEND(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E91630",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_SCRIPTED_ENVIRONMENT_MODIFIER_BLEND",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (float) -> void: 14334ae50 on singleton 0x14856e340 takes the current script's active entry and, for each listed modifier of type 2..4, calls 144343870(hash, 0, value) on the map 0x14ab468c0 beside the weather globals; scripts set it with 0xE9A4 and 0x6705 from one 0..1 progress after 0x9E16(preset hash, 0)"
}
```
