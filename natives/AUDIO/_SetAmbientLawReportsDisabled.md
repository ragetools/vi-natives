---
ns: AUDIO
aliases: ["RELEASE_SCRIPT_AUDIO_BANK"]
confidence: rage.tools estimate low
---
## _SET_AMBIENT_LAW_REPORTS_DISABLED

```c
// 0x1AED1E50F066E3A8
void _SET_AMBIENT_LAW_REPORTS_DISABLED();
```

## Research
```json
{
 "rva": "0x04BF8310",
 "calls": 9,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "AUDIO::_SET_AMBIENT_LAW_REPORTS_DISABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 0 args -> 14246cad0 clears DAT_14a9fbdd4 (1 at init 145ba7580), which gates the ambient generator 14035e780 of the report queue; called right before AUDIO.CANCEL_ALL_POLICE_REPORTS; sorts before SET_AMBIENT_VOICE_NAME",
 "scripthook_vi_guess": "RELEASE_SCRIPT_AUDIO_BANK",
 "scripthook_vi_confidence": "inferred-medium"
}
```
