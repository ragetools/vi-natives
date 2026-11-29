---
ns: GRAPHICS
aliases: ["UI3DSCENE_CLEAR_PATCHED_DATA"]
confidence: rage.tools estimate low
---
## _UNSET_LIGHTING_OVERRIDES

```c
// 0x7FD1CCEAE434BF6D
void _UNSET_LIGHTING_OVERRIDES();
```

## Research
```json
{
 "rva": "0x03C17D40",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "GRAPHICS::_UNSET_LIGHTING_OVERRIDES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> 143c21ca0: clears list 0x1499a3008 (1440575e0) and, when feature hash 0x3e1bafe6 (1409d3e80, cached) is on, runs 1433598c0; the script calls it on cleanup just before _DISABLE_FAR_ARTIFICIAL_LIGHTS(0); purpose unknown; bracket after BB70",
 "scripthook_vi_guess": "UI3DSCENE_CLEAR_PATCHED_DATA",
 "scripthook_vi_confidence": "inferred-medium"
}
```
