---
ns: STREAMING
aliases: ["RELEASE_SCRIPT_ASSET"]
confidence: rage.tools estimate low
---
## _RELEASE_BUNDLE

```c
// 0x11DFF31D77ECA3F6
void _RELEASE_BUNDLE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD5BE0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STREAMING::_RELEASE_BUNDLE",
 "estimate_confidence": "low",
 "estimate_evidence": "Binary-searches sorted table 0x1492e2848 (0x90-byte entries) for the id and appends it to release list 0x1492e1dc0 unless already there; sibling of 0xA5E1, called once from Method_4(this.f_C)."
}
```
