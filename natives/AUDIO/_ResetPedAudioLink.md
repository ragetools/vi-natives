---
ns: AUDIO
confidence: rage.tools estimate low
---
## _RESET_PED_AUDIO_LINK

```c
// 0x134DBE063DED7CF7
void _RESET_PED_AUDIO_LINK(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF8080",
 "calls": 17,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "AUDIO::_RESET_PED_AUDIO_LINK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 144c04460 -> 1437e1330: removes the entry keyed by hash from the ped component slot 0x42 list (the list 80B9 reads); scripts pass the hash given to 0x8E9AFE80626AEE27 (0x62F33665, 0xD82DFAC8) on cleanup"
}
```
