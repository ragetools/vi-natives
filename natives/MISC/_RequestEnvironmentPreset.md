---
ns: MISC
confidence: rage.tools estimate low
---
## _REQUEST_ENVIRONMENT_PRESET

```c
// 0x5F1FCCF0AE7A57DB
BOOL _REQUEST_ENVIRONMENT_PRESET(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8F440",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_REQUEST_ENVIRONMENT_PRESET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> bool: 1433472f0 on singleton 0x14856e340 (1417f9690) inserts the hash for the current script thread (1433472a0); same singleton as 0x9E16 (starts a transition, e.g. 0x919F3158 mission_billionairefun_clouds), 0x53E6 (is-active check), 0x3CFD (release) and the blend setters 0xB95D / 0xE9A4 / 0x6705 (modifiers, time, weather); scripts pair 5F1F with 53E6 and 3CFD on one hash"
}
```
