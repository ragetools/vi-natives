---
ns: AUDIO
confidence: rage.tools estimate low
---
## _SET_IS_LAW_REPORTING_ENABLED

```c
// 0x363CA2A4A1B8B6E3
void _SET_IS_LAW_REPORTING_ENABLED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF8C40",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_SET_IS_LAW_REPORTING_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> DAT_14a9fbdd1, the enable flag 37C2 tests before posting (1 at init); scripts pass 1; true neighbours are SET_HORN_ENABLED..SET_IS_SCRIPTED_SPEECH_DISABLED (STOP_PED_SPEAKING and DISABLE_PED_PAIN_AUDIO lie between and break order)"
}
```
