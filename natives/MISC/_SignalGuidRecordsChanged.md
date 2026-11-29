---
ns: MISC
confidence: rage.tools estimate low
---
## _SIGNAL_GUID_RECORDS_CHANGED

```c
// 0x6333D8C15BF7E81A
void _SIGNAL_GUID_RECORDS_CHANGED();
```

## Research
```json
{
 "rva": "0x04A95620",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MISC::_SIGNAL_GUID_RECORDS_CHANGED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> 144a9ac30: 140410080 rebuilds the condition context, then walks the records of 14a922ec8 and, for each whose GUID (145258940) is in the GUID map 14a922c08 with state byte +0x20 <= 1, re-evaluates it (1452588f0 / 145258af0) and calls 142b2da30; two story callers on a mode bit; sorts after SHOULD_WEAPON_BE_DISCARDED_WHEN_SWAPPED, before SMASH_VEHICLE_WINDOW"
}
```
