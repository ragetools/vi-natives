---
ns: MISC
aliases: ["_HAS_DEEPLINK_PARAM"]
confidence: rage.tools estimate low
---
## _HAS_PENDING_DEEPLINK_PARAM

```c
// 0x2CA5AF396475846F
BOOL _HAS_PENDING_DEEPLINK_PARAM(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD3840",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_HAS_PENDING_DEEPLINK_PARAM",
 "estimate_confidence": "low",
 "estimate_evidence": "If a time/availability check passes, probes the hash map (0x18-byte entries) of the singleton whose +8/+0x10 0x4772/0x3D57 read; shared.cs filters a hash list with it. Deeplink noun from earlier analysis, unconfirmed."
}
```
