---
ns: AUDIO
confidence: rage.tools estimate low
---
## _OVERRIDE_PED_SPEECH_FLAG_50

```c
// 0x0F03683D848CC760
void _OVERRIDE_PED_SPEECH_FLAG_50(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF6F90",
 "calls": 76,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "AUDIO::_OVERRIDE_PED_SPEECH_FLAG_50",
 "estimate_confidence": "low",
 "estimate_evidence": "144c05c70: ped speech component (144fa1860, as SET_PED_IS_DRUNK) +0xe48 bit 50 = !toggle; scripts pass 0 on entering a vehicle/setup and 1 when leaving; meaning of the bit unread"
}
```
