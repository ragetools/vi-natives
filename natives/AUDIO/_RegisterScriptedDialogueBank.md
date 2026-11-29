---
ns: AUDIO
confidence: rage.tools estimate low
---
## _REGISTER_SCRIPTED_DIALOGUE_BANK

```c
// 0x214EBCB20C3E758F
void _REGISTER_SCRIPTED_DIALOGUE_BANK(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF7AF0",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_REGISTER_SCRIPTED_DIALOGUE_BANK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> 142f71ac0: unless DAT_147eff158 (system off), 142f05be0 activates the hash in table DAT_147efe944/948 (0x28-byte entries, loaded byte +0x21 read by 0x49243ABE); scripts call 0x49243ABE right after; same DAT_147efe9xx block as C76D/D103; the noun is a guess; sorts after REGISTER_SCRIPT_WITH_AUDIO"
}
```
