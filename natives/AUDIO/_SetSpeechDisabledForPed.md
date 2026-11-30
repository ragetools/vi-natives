---
ns: AUDIO
aliases: ["_SET_SPEECH_BLOCKED_FOR_PED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_SPEECH_DISABLED_FOR_PED

```c
// 0xEF70C8D858ADD389
void _SET_SPEECH_DISABLED_FOR_PED(Ped p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04BF9530",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Resolves ped, gets its sub-object and sets bit 4 of a flags qword at +0xe50. Always called just before STOP_PED_SPEAKING and DISABLE_PED_PAIN_AUDIO on a scared/silenced ped. | third blind reading agrees: _SET_SPEECH_DISABLED_FOR_PED"
}
```
