---
ns: AUDIO
aliases: ["RELEASE_SCRIPT_AUDIO_BANK", "_SET_AMBIENT_LAW_REPORTS_DISABLED"]
confidence: rage.tools estimate low
---
## _SET_AMBIENT_POLICE_REPORTS_DISABLED

```c
// 0x1AED1E50F066E3A8
void _SET_AMBIENT_POLICE_REPORTS_DISABLED();
```

## Research
```json
{
 "rva": "0x04BF8310",
 "calls": 9,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "AUDIO::_SET_AMBIENT_POLICE_REPORTS_DISABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "0 args: clears DAT_14a9fbdd4 (1 at init), which gates the ambient generator of the law report queue; always called right before CANCEL_ALL_POLICE_REPORTS; modpapi's RELEASE_SCRIPT_AUDIO_BANK sorts outside the window",
 "scripthook_vi_guess": "RELEASE_SCRIPT_AUDIO_BANK",
 "scripthook_vi_confidence": "inferred-medium"
}
```
