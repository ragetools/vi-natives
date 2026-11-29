---
ns: PAD
confidence: rage.tools estimate low
---
## _CLEAR_INPUT_STATE_OVERRIDE

```c
// 0x3C57127C15FAD15A
void _CLEAR_INPUT_STATE_OVERRIDE(unsigned int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC7BD0",
 "calls": 110,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PAD::_CLEAR_INPUT_STATE_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) looks up the registry DAT_14ab77b90 (input-action/layer map that FUN_1436e9720 reads sticks 0x165/0x166 through) and, for entry kind +0x19 == 1, zeroes +0x18; setter 0x5E0E983A5EDC26DE sorts in SET_INPUT_EXCLUSIVE..SET_PED_ACCURACY, so the shared stem lies in (INPUT_EXCLUSIVE, PED_ACCURACY); here after CLEAR_FLOATING_HELP; STATE_OVERRIDE guessed"
}
```
