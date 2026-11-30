---
ns: AUDIO
aliases: ["_IS_PED_SPEAKING_DISABLED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_PED_SCRIPTED_SPEECH_DISABLED

```c
// 0xD7F9C3F341479E19
BOOL _IS_PED_SCRIPTED_SPEECH_DISABLED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF4420",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Reads bit 1 of byte 0x4a of the ped's audio object, true when none; carjacking script checks it before IS_PED_IN_CURRENT_CONVERSATION. | third blind reading agrees: _IS_PED_SPEECH_DISABLED"
}
```
