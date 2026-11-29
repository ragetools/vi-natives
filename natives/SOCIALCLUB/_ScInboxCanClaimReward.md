---
ns: SOCIALCLUB
confidence: rage.tools estimate low
---
## _SC_INBOX_CAN_CLAIM_REWARD

```c
// 0x30B517F0D9A361B2
BOOL _SC_INBOX_CAN_CLAIM_REWARD(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04C16550",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SOCIALCLUB::_SC_INBOX_CAN_CLAIM_REWARD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (message Guid, bool) -> result: message found by Guid (14323eb60), reward read (14323d750), available (143240180), then 142afe9e0(DAT_14aae3b70..., bool) or 1429314e0(&id, bool); 3 when missing; scripts require 0x296D true and this == 0 before offering the claim"
}
```
