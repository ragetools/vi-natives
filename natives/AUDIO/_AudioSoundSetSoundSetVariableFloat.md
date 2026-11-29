---
ns: AUDIO
confidence: rage.tools exe-behaviour
---
## _AUDIO_SOUND_SET_SOUND_SET_VARIABLE_FLOAT

```c
// 0x6DFA31CE5F28660F
void _AUDIO_SOUND_SET_SOUND_SET_VARIABLE_FLOAT(int p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF1CC0",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(sound idx, hash, float): pool B, FUN_1448633e0 finds or adds the hash among 8 (hash,value) slots at +0x30..+0x6C and stores the float; call sites pass joaat(\"Apply\") 0xE865CDE8; mirrors _AUDIO_SOUNDBANK_SOUND_SET_VARIABLE_FLOAT; next handler EDE0 is the INT twin"
}
```
